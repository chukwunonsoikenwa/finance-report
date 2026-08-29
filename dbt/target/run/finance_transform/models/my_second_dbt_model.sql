
  
    

  create  table "finance_data"."dev_dev"."my_second_dbt_model__dbt_tmp"
  
  
    as
  
  (
    select distinct on (symbol)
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
from "finance_data"."dev_dev"."my_first_dbt_model"
order by symbol, quote_time desc nulls last, id desc
  );
  