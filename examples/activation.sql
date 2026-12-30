-- share of new accounts that send a first invoice within 3 days
select count(distinct e.account_id) as activated, count(distinct a.id) as created
from accounts a
left join events e on e.account_id = a.id
  and e.name = 'invoice_sent'
  and e.occurred_at < a.created_at + interval '3 days'
where a.created_at >= date '2026-05-04' and a.created_at < date '2026-05-11';
