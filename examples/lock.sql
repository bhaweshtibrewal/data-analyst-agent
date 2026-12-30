-- invoices waiting to be sent
select id, status
from invoices
where status = 'pending'
for update;
