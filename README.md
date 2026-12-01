# dbt Crypto Analytics

dbt project for crypto market analytics on public blockchain data (BigQuery).

## Features

- Incremental fact/dimension models for on-chain transactions
- Automated data quality tests (schema + data quality)
- dbt docs for documentation generation
- Targets Keyrock (Senior Data Engineer) and CoinGate/Zable requirements

## Project Structure

```
dbt-crypto-analytics/
├── dbt_project.yml         # Project configuration
├── profiles.yml.example    # Profile template
├── README.md               # This file
├── models/
│   ├── stg/                # Staging models
│   ├── mart/               # Mart/analytics models
│   └── schema.yml          # Model schema definitions + tests
├── analyses/               # Ad-hoc SQL analyses
├── macros/                 # Custom dbt macros
├── tests/                  # Generic tests
└── snapshots/              # Slowly changing dimensions
```

## Getting Started

### Prerequisites

- Python 3.10+
- dbt-core >= 1.8
- dbt-bigquery >= 1.8
- BigQuery service account with project access

### Install

```bash
pip install dbt-bigquery
```

### Configure

```bash
cp profiles.yml.example ~/.dbt/profiles.yml
# Edit ~/.dbt/profiles.yml with your GCP project ID and dataset
```

### Run

```bash
dbt debug           # Validate connection
dbt build           # Run models + tests
dbt docs generate   # Generate documentation
dbt docs serve      # Serve docs locally
```

## Data Model

| Layer | Models | Description |
|-------|--------|-------------|
| Staging | `stg_transactions`, `stg_blocks` | Raw → clean raw tables |
| Mart | `fact_daily_tx_volume`, `dim_addresses` | Aggregated analytics |

## Lessons Learned

- Incremental models require careful partition key management to avoid double-counting.
- Tests (schema, uniqueness, referential integrity) catch data quality issues before production.
- dbt docs provides a single source of truth for data consumers and auditors.

## License

MIT