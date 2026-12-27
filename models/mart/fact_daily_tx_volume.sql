-- Mart: daily transaction volume per asset.
select
    block_date as transaction_date,
    asset,
    count(*) as tx_count,
    round(sum(amount), 4) as total_amount,
    round(sum(volume_usd), 2) as total_volume_usd,
    round(sum(gas_fee_usd), 2) as total_gas_fee_usd,
    round(avg(token_price_usd), 2) as avg_token_price_usd
from {{ ref('stg_transactions') }}
group by block_date, asset
