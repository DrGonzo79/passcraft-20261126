# Architecture

The public GitHub Pages app is a Next.js 16 static export. It reads `data/demo.json`, calls a deterministic TypeScript model locally, and contains no secrets or network dependency. The FastAPI source exposes `/health` and `/model`, validates ranges with Pydantic, and uses the same fixture in integration tests. It is intentionally not deployed.

Production evolution: browser → authenticated Next.js app → FastAPI → Postgres; asynchronous CSV normalization runs in a worker with idempotency keys. Emit structured events for scenario changes, approvals, import failures, redemption anomalies, and report generation. Financial computations are versioned pure functions with golden fixtures. Tenant boundaries, role-based approvals, encrypted storage, retention controls, and an audit log precede real merchant data.
