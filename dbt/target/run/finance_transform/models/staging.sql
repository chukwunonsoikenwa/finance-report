
  
    

  create  table "finance_data"."dev_dev"."staging__dbt_tmp"
  
  
    as
  
  (
    

select
	id,
	symbol,
	current_price,
	day_high,
	day_low,
	opening_price,
    quote_time AT TIME ZONE 'UTC' AT TIME ZONE 'America/New_York' AS quote_time
from "finance_data"."dev"."raw_finance_data"
  );
  