#!/usr/bin/env python3
"""Fetch public TokenBuddy pricing & 7d benchmark telemetry into data/ snapshots."""
import csv
import datetime
import json
import pathlib
import urllib.request

ORIGIN = "https://tokenbuddy.site"
UA = "TokenBuddy-Ecosystem-DataSync/1.0"
DATA_DIR = pathlib.Path(__file__).resolve().parent.parent / "data"


def fetch_json(path: str) -> dict:
    req = urllib.request.Request(ORIGIN + path, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as res:
        return json.loads(res.read().decode("utf-8"))


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    pricing_raw = fetch_json("/api/pricing")
    models_raw = pricing_raw.get("data", [])
    names = {m.get("model_name", "") for m in models_raw}

    # Filter canonical public models (deduplicate -ccmax / -hx variants when base exists)
    canonical = []
    for m in models_raw:
        name = (m.get("model_name") or "").strip()
        if not name:
            continue
        if name.endswith("-ccmax") and name[:-6] in names:
            continue
        if name.endswith("-hx") and name[:-3] in names:
            continue
        quota_type = m.get("quota_type", 0)
        input_per_1m = round(float(m.get("model_ratio", 0)) * 2.0, 6) if quota_type == 0 else None
        output_per_1m = (
            round(input_per_1m * float(m.get("completion_ratio", 1)), 6)
            if input_per_1m is not None
            else None
        )
        per_call_usd = round(float(m.get("model_price", 0)), 6) if quota_type == 1 else None
        canonical.append(
            {
                "model_id": name,
                "billing_mode": "per_request" if quota_type == 1 else "per_1m_tokens",
                "input_usd_per_1m": input_per_1m,
                "output_usd_per_1m": output_per_1m,
                "per_request_usd": per_call_usd,
                "endpoints": m.get("supported_endpoint_types") or [],
                "url": f"{ORIGIN}/pricing/{name}",
            }
        )
    canonical.sort(key=lambda x: x["model_id"])

    (DATA_DIR / "pricing.json").write_text(
        json.dumps(
            {
                "source": f"{ORIGIN}/api/pricing",
                "updated_at": now,
                "topup_surcharge_percent": 0,
                "model_count": len(canonical),
                "models": canonical,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )

    with (DATA_DIR / "pricing.csv").open("w", newline="", encoding="utf-8") as fp:
        w = csv.writer(fp)
        w.writerow(["model_id", "billing_mode", "input_usd_per_1m", "output_usd_per_1m", "per_request_usd", "endpoints", "url"])
        for row in canonical:
            w.writerow(
                [
                    row["model_id"],
                    row["billing_mode"],
                    "" if row["input_usd_per_1m"] is None else row["input_usd_per_1m"],
                    "" if row["output_usd_per_1m"] is None else row["output_usd_per_1m"],
                    "" if row["per_request_usd"] is None else row["per_request_usd"],
                    "|".join(row["endpoints"]),
                    row["url"],
                ]
            )

    bench_raw = fetch_json("/api/benchmarks?period=7d")
    bdata = bench_raw.get("data", {})
    (DATA_DIR / "benchmarks.json").write_text(
        json.dumps(
            {
                "source": f"{ORIGIN}/api/benchmarks?period=7d",
                "updated_at": now,
                "period": bdata.get("period", "7d"),
                "model_count": len(bdata.get("models", [])),
                "models": bdata.get("models", []),
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )

    data_readme = f"""# TokenBuddy Public Pricing & Telemetry Dataset

Machine-readable public snapshots exported directly from [`https://tokenbuddy.site/api/pricing`]({ORIGIN}/api/pricing) and [`https://tokenbuddy.site/api/benchmarks?period=7d`]({ORIGIN}/api/benchmarks?period=7d).

- **Last updated (UTC)**: `{now}`
- **Canonical public models**: `{len(canonical)}`
- **7-day benchmarked models**: `{len(bdata.get('models', []))}`
- **Top-up surcharge**: `0%` (vs `5.5%` on OpenRouter)
- **Files**:
  - [`pricing.csv`](pricing.csv) — Flat CSV of canonical public models and per-1M / per-request USD pricing
  - [`pricing.json`](pricing.json) — Structured JSON pricing catalog
  - [`benchmarks.json`](benchmarks.json) — Live 7-day success rate, request count, and measured latency telemetry

Updated automatically every Monday via GitHub Actions.
"""
    (DATA_DIR / "README.md").write_text(data_readme, encoding="utf-8")
    print(f"Synced {len(canonical)} canonical models and {len(bdata.get('models', []))} benchmark rows.")


if __name__ == "__main__":
    main()
