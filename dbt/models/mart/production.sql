{{ config(materialized='table') }}
select * from {{ref ('staging')}}
order by quote_time desc