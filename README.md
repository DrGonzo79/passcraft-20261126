# Passcraft

Interactive prototype for profit-designed restaurant season passes. Operators tune price, scarcity, visits, redemption, and incremental spend; inspect transparent contribution math; generate a location playbook; and define a matched-baseline test.

All brand, offer, and outcome data are fictional demo fixtures. The static frontend is deployable to GitHub Pages. The Python/FastAPI model is tested source and is **not publicly hosted**.

## Run

Requires Node 26.12.1 and Python 3.12+.

```bash
npm ci
npm run dev

cd api
uv sync --locked --dev
uv run pytest
uv run uvicorn main:app --reload
```

## Verify

```bash
npm run typecheck
npm run test:e2e
npm run build
npm audit --audit-level=high
cd api && uv run pytest
```

## Product thesis

The paid wedge is profitability design, operational rollout, and incrementality measurement inside a merchant's existing POS—not a replacement loyalty app. Read `research/notes.md` and the docs for evidence, uncertainty, economics, architecture, and the CEO review.

Source: [IdeaBrowser Idea of the Day](https://www.ideabrowser.com/hub/ideas/today), November 26, 2026. This repository contains derived analysis, not the source report.
