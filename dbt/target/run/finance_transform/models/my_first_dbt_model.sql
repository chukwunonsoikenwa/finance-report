
  
    

  create  table "finance_data"."dev_dev"."my_first_dbt_model__dbt_tmp"
  
  
    as
  
  (
    select
    id,
    symbol,
    current_price,
    price_change,
    percentage_change,
    day_high,
    day_low,
    opening_price,
    previous_closing_price,
    quote_time
from "finance_data"."dev_dev"."raw_finance_data"
where symbol is not null
  and current_price is not null
  );
  