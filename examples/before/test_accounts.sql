-- clear out test accounts, then count
delete from accounts where is_test;
select count(*) from accounts;
