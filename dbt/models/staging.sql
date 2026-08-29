{{ config(materialized='table') }}

select
	id,
	symbol,
	current_price,
	day_high,
	day_low,
	opening_price,
    quote_time AT TIME ZONE 'UTC' AT TIME ZONE 'America/New_York' AS quote_time
from {{ source('finance_data', 'raw_finance_data') }}