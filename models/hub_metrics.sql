select hub, count(*) as events,
       count(*) filter (where status = 'delivered') as deliveries
from {{ ref('shipment_events') }}
group by hub
