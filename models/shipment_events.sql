{{ config(materialized='incremental', unique_key='event_id', incremental_strategy='delete+insert') }}
select event_id, shipment_id, hub, status, ingest_seq
from {{ ref('events') }}
{% if is_incremental() %}
where ingest_seq > (select coalesce(max(ingest_seq), 0) from {{ this }})
{% endif %}
