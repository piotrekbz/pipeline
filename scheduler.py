import schedule
import time
from pipeline import pipeline
schedule.every(10).seconds.do(pipeline)
while True:
    schedule.run_pending()
    time.sleep(1)