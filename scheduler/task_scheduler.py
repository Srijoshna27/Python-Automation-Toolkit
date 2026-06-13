import schedule
import time

class TaskScheduler:

    def run_task(self, task, interval=10):

        schedule.every(interval).seconds.do(task)

        print(
            f"Task scheduled every {interval} seconds"
        )

        while True:

            schedule.run_pending()

            time.sleep(1)