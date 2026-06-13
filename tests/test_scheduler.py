from scheduler.task_scheduler import TaskScheduler

def my_task():

    print(
        "Automation Toolkit Task Running..."
    )

scheduler = TaskScheduler()

scheduler.run_task(
    my_task,
    interval=5
)