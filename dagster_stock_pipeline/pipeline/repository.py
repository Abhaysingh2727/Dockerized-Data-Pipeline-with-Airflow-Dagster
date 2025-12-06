from dagster import repository
from jobs.stock_job import stock_job

@repository
def stock_repo():
    return [stock_job]
