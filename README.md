# dbt Crypto Analytics

A small dbt project for crypto transaction analytics. It runs **credential-free
on DuckDB** from a synthetic seed fixture so the models and data tests execute
locally and in CI; point the profile at a real warehouse (e.g. BigQuery) for
production data.

> The data in `seeds/raw_transactions.csv` is a small **synthetic fixture**
> (dummy addresses, 7 transactions over 2 days). It is not mainnet data.

## Models

| Layer | Model | Description |
|-------|-------|-------------|
| Staging | `stg_transactions` (`models/stg/`) | Typed transaction rows with derived `volume_usd` |
| Mart | `fact_daily_tx_volume` (`models/mart/`) | Daily per-asset tx count, amount, USD volume, gas fees |
| Mart | `dim_addresses` (`models/mart/`) | One row per address with first/last seen date and total volume |

## Project Structure

```
dbt-crypto-analytics/
├── dbt_project.yml
├── profiles.yml            # local DuckDB profile (no credentials)
├── models/
│   ├── stg/stg_transactions.sql
│   ├── mart/fact_daily_tx_volume.sql
│   ├── mart/dim_addresses.sql
│   └── schema.yml          # model definitions + schema tests
├── seeds/raw_transactions.csv
├── tests/
│   ├── assert_positive_daily_volume.sql
│   └── test_dbt_models.py   # runs dbt build, asserts mart values
└── requirements.txt
```

## Getting Started

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt          # dbt-core + dbt-duckdb + pytest

dbt build --profiles-dir . --project-dir .   # seeds + models + 16 schema tests + 1 singular test
pytest -q                                     # runs dbt build and checks the mart values
```

`dbt build` writes `target/crypto_analytics.duckdb` (gitignored). To use a real
warehouse, replace the `profiles.yml` output with your adapter and load real
data into the seed/source tables.

## Notes / Limits

- Scope is intentionally small and honest: a 2-day synthetic fixture, not a
  warehouse deployment.
- Incremental materialisations and snapshots from earlier drafts are not
  implemented here; all models are view/table materialisations.

## License

Apache-2.0 — see [LICENSE](LICENSE). Copyright notice in [NOTICE](NOTICE).
