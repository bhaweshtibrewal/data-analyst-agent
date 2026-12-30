-- count without test accounts
select count(*) from accounts where not is_test;
