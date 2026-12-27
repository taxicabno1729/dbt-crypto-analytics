-- Staging model: clean raw transaction rows with derived USD volume.
select
    tx_hash,
    cast(block_number as integer) as block_number,
    cast(block_timestamp as timestamp) as block_timestamp,
    lower(from_address) as from_address,
    lower(to_address) as to_address,
    upper(asset) as asset,
    cast(amount as double) as amount,
    cast(token_price_usd as double) as token_price_usd,
    round(cast(amount as double) * cast(token_price_usd as double), 2) as volume_usd,
    cast(gas_fee_usd as double) as gas_fee_usd,
    cast(block_timestamp as date) as block_date
from {{ ref('raw_transactions') }}
where tx_hash is not null
