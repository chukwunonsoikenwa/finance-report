FROM xemuliam/dbt:bigquery

RUN python -m pip install --no-cache-dir \
    dbt-core==1.11.11 \
    dbt-postgres==1.11.0 \
    && python -m pip uninstall -y dbt-bigquery
