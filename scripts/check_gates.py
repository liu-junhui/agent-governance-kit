#!/usr/bin/env python3
"""Deterministic Governance Gate Enforcer (Gates 1–4)."""

import argparse
import ast
import hashlib
import json
import re
import sys
from pathlib import Path

STATE_DIR = Path(".governance/state")
HASH_FILE = STATE_DIR / "test_hashes.json"
RED_LOG = STATE_DIR / "red_test_output.log"
REVIEW_REPORT = STATE_DIR / "review_report.json"
RUNTIME_REPORT = STATE_DIR / "runtime_report.json"


def fail(msg: str) -> None:
    print(f"[GATE FAILED] {msg}", file=sys.stderr)
    sys.exit(1)


def ok(msg: str) -> None:
    print(f"[GATE PASSED] {msg}")


def find_active_spec(spec_arg: str | None) -> Path:
    if spec_arg:
        p = Path(spec_arg)
        if not p.exists():
            fail(f"Spec directory not found: {p}")
        return p
    specs_root = Path("specs")
    if not specs_root.exists():
        fail("No specs/ directory found.")
    candidates = sorted(
        [d for d in specs_root.iterdir() if d.is_dir() and d.name != "000-example-feature"]
    )
    if not candidates:
        fail("No active feature directory found under specs/ (create e.g. specs/001-my-feature).")
    return candidates[-1]


def check_doc_complete_and_approved(doc_path: Path, require_approval: bool = True) -> str:
    if not doc_path.exists():
        fail(f"Missing required document: {doc_path}")
    text = doc_path.read_text(encoding="utf-8")
    if not text.strip():
        fail(f"Document is empty: {doc_path}")
    if re.search(r"\b(TODO|TBD)\b", text):
        fail(f"Unresolved TODO/TBD placeholder found in {doc_path}")
    if require_approval:
        match = re.search(r"\*\*Approved-By:\*\*\s*(.+)", text)
        if not match or match.group(1).strip().upper() in {"", "PENDING", "NONE"}:
            fail(f"Human sign-off missing in {doc_path} (**Approved-By:** must not be PENDING).")
    return text


def gate_1(spec_dir: Path) -> None:
    check_doc_complete_and_approved(spec_dir / "spec.md", require_approval=True)
    check_doc_complete_and_approved(spec_dir / "plan.md", require_approval=True)
    check_doc_complete_and_approved(spec_dir / "tasks.md", require_approval=False)
    ok(f"Gate 1 passed for {spec_dir} (spec, plan, tasks complete & human-approved).")


def collect_black_box_files() -> list[Path]:
    files: list[Path] = []
    for folder in ("tests/acceptance", "tests/e2e"):
        p = Path(folder)
        if p.exists():
            files.extend(sorted(f for f in p.rglob("*.py") if f.is_file()))
    return files


def verify_no_src_imports(test_files: list[Path]) -> None:
    for tf in test_files:
        tree = ast.parse(tf.read_text(encoding="utf-8"), filename=str(tf))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name == "src" or alias.name.startswith("src."):
                        fail(f"Black-box violation in {tf}: imports '{alias.name}'")
            elif isinstance(node, ast.ImportFrom):
                if node.module and (node.module == "src" or node.module.startswith("src.")):
                    fail(f"Black-box violation in {tf}: imports from '{node.module}'")


def verify_fr_traceability(spec_text: str, test_files: list[Path]) -> None:
    required_frs = set(re.findall(r"`(FR-\d{3})`", spec_text))
    if not required_frs:
        return
    covered_frs: set[str] = set()
    for tf in test_files:
        content = tf.read_text(encoding="utf-8")
        covered_frs.update(re.findall(r'req\(["\'](FR-\d{3})["\']\)', content))
    missing = sorted(required_frs - covered_frs)
    if missing:
        fail(f"Missing black-box acceptance tests for requirements: {', '.join(missing)}")


def compute_hashes(test_files: list[Path]) -> dict[str, str]:
    hashes: dict[str, str] = {}
    for tf in test_files:
        digest = hashlib.sha256(tf.read_bytes()).hexdigest()
        hashes[tf.as_posix()] = digest
    return hashes


def gate_2(spec_dir: Path) -> None:
    gate_1(spec_dir)
    spec_text = (spec_dir / "spec.md").read_text(encoding="utf-8")
    test_files = collect_black_box_files()
    if not test_files:
        fail("No black-box test files found in tests/acceptance/ or tests/e2e/.")
    verify_no_src_imports(test_files)
    verify_fr_traceability(spec_text, test_files)
    if not RED_LOG.exists() or not RED_LOG.read_text(encoding="utf-8").strip():
        fail(f"Missing Red-test failure proof log at {RED_LOG}.")
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    hashes = compute_hashes(test_files)
    HASH_FILE.write_text(json.dumps(hashes, indent=2, sort_keys=True), encoding="utf-8")
    ok(f"Gate 2 passed: {len(test_files)} black-box test files verified & locked in {HASH_FILE}.")


def gate_3() -> None:
    if not HASH_FILE.exists():
        fail(f"Missing {HASH_FILE}. Gate 2 must run before Gate 3.")
    expected = json.loads(HASH_FILE.read_text(encoding="utf-8"))
    current = compute_hashes(collect_black_box_files())
    if expected != current:
        fail("TAMPER ALERT: tests/acceptance/ or tests/e2e/ modified after Gate 2 lock!")
    ok("Gate 3 passed: Black-box acceptance & E2E test hashes match Gate 2 lock.")


def gate_4(spec_dir: Path) -> None:
    gate_3()
    if not REVIEW_REPORT.exists():
        fail(f"Missing adversarial review report: {REVIEW_REPORT}")
    review = json.loads(REVIEW_REPORT.read_text(encoding="utf-8"))
    blocking = [
        f for f in review.get("findings", [])
        if str(f.get("severity", "")).upper() in {"CRITICAL", "HIGH"}
    ]
    if review.get("status", "").upper() != "PASS" or blocking:
        fail(f"Adversarial review blocked merge ({len(blocking)} CRITICAL/HIGH findings).")
    if not RUNTIME_REPORT.exists():
        fail(f"Missing runtime verification report: {RUNTIME_REPORT}")
    runtime = json.loads(RUNTIME_REPORT.read_text(encoding="utf-8"))
    if runtime.get("status", "").upper() != "PASS":
        fail("Runtime verification report status is not PASS.")
    ok("Gate 4 passed: Adversarial review and runtime verification passed successfully.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Deterministic Governance Gate Enforcer")
    parser.add_argument("--gate", type=int, choices=[1, 2, 3, 4], help="Run specific gate check")
    parser.add_argument("--spec", type=str, help="Path to specific spec directory")
    parser.add_argument("--auto", action="store_true", help="Auto-detect current repository state")
    args = parser.parse_args()

    STATE_DIR.mkdir(parents=True, exist_ok=True)

    if args.gate:
        spec_dir = find_active_spec(args.spec)
        if args.gate == 1:
            gate_1(spec_dir)
        elif args.gate == 2:
            gate_2(spec_dir)
        elif args.gate == 3:
            gate_3()
        elif args.gate == 4:
            gate_4(spec_dir)
    elif args.auto:
        # Auto-run sequence
        try:
            spec_dir = find_active_spec(None)
            gate_1(spec_dir)
            if HASH_FILE.exists():
                gate_3()
            if REVIEW_REPORT.exists():
                gate_4(spec_dir)
            print("[AUTO-GATES] All present gates passed successfully.")
        except SystemExit as e:
            sys.exit(e.code)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
