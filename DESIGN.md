# DESIGN.md — UI/UX Design System & Tokens

## 1. Visual Theme & Principles
* **Aesthetic:** Modern, clean, accessible (WCAG AA compliant), leveraging Tailwind CSS or Material Design principles.
* **Typography:** Inter / system sans-serif font stack with clear type scales (`text-xs`, `text-sm`, `text-base`, `text-lg`, `text-xl`, `text-2xl`).
* **Color Palette:** Neutral slate backgrounds (`bg-slate-50` / `bg-slate-900`), crisp primary accents (`indigo-600` / `blue-500`), semantic alert colors (`emerald-650` for success, `amber-500` for warning, `rose-600` for error).

## 2. Component Layout & Spacing
* **Spacing Scale:** 4px base grid (`space-y-2` = 8px, `space-y-4` = 16px, `space-y-6` = 24px).
* **Interactive States:** All clickable elements must feature visible focus rings (`focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500`) and smooth hover transitions (`transition-colors duration-150`).
