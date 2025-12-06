from dagster import job, op, In, Nothing, schedule, RunRequest, hourly_schedule
import os
from ops.fetch_and_store import fetch_and_store_op

@job
def stock_job():
    fetch_and_store_op()

# An hourly schedule — dagster-daemon will pick this up
@hourly_schedule(job=stock_job, start_date=None)
def hourly_stock_schedule(_context):
    return {}
