from tasks import tasks
def delete_task():
    n=input("Task Number:")
    tasks.pop(n-1)

