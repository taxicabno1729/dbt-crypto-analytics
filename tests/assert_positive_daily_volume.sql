-- Singular test: daily volume totals must be positive and USD amounts non-negative.
select *
from {{ ref('fact_daily_tx_volume') }}
where tx_count <= 0 or total_volume_usd < 0
