# TokenBuddy Public Pricing & Telemetry Dataset

Machine-readable public snapshots exported directly from [`https://tokenbuddy.site/api/pricing`](https://tokenbuddy.site/api/pricing) and [`https://tokenbuddy.site/api/benchmarks?period=7d`](https://tokenbuddy.site/api/benchmarks?period=7d).

- **Last updated (UTC)**: `2026-12-20T16:25:37Z`
- **Canonical public models**: `60`
- **7-day benchmarked models**: `74`
- **Top-up surcharge**: `0%` (vs `5.5%` on OpenRouter)
- **Files**:
  - [`pricing.csv`](pricing.csv) — Flat CSV of canonical public models and per-1M / per-request USD pricing
  - [`pricing.json`](pricing.json) — Structured JSON pricing catalog
  - [`benchmarks.json`](benchmarks.json) — Live 7-day success rate, request count, and measured latency telemetry

Updated automatically every Monday via GitHub Actions.
