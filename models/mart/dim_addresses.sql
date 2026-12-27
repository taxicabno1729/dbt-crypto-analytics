-- Mart: address dimension derived from transaction senders/recipients.
with addresses as (
    select from_address as address, block_date, volume_usd from {{ ref('stg_transactions') }}
    union all
    select to_address as address, block_date, volume_usd from {{ ref('stg_transactions') }}
)
select
    address,
    min(block_date) as first_seen_date,
    max(block_date) as last_seen_date,
    count(*) as appearance_count,
    round(sum(volume_usd), 2) as total_volume_usd
from addresses
group by address
