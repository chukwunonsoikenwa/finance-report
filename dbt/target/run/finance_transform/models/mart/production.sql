
  
    

  create  table "finance_data"."dev_dev"."production__dbt_tmp"
  
  
    as
  
  (
    
select * from "finance_data"."dev_dev"."staging"
order by quote_time desc
  );
  