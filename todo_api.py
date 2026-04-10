import requests

class TodoAPI:
    def __init__(self):
        self.endpoint = "https://todo.pixegami.io"

    def create_task(self, payload):
        url = f"{self.endpoint}/create-task"
        print(f"Calling URL: {url}")
        return requests.put(f"{self.endpoint}/create-task", json=payload)

    def update_task(self, payload):
        return requests.put(f"{self.endpoint}/update-task", json=payload)

    def get_task(self, task_id):
        return requests.get(f"{self.endpoint}/get-task/{task_id}")

    def list_tasks(self, user_id):
        return requests.get(f"{self.endpoint}/list-tasks/{user_id}")

    def delete_task(self, task_id):
        return requests.delete(f"{self.endpoint}/delete-task/{task_id}")