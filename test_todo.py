def test_can_create_task(api, task_payload):
    # Create Task
    create_response = api.create_task(task_payload)
    assert create_response.status_code == 200

    task_id = create_response.json()["task"]["task_id"]

    # Get and Verify Task
    get_response = api.get_task(task_id)
    assert get_response.status_code == 200

    data = get_response.json()
    assert data["content"] == task_payload["content"]
    assert data["user_id"] == task_payload["user_id"]


def test_can_delete_task(api, task_payload):
    # Create
    create_res = api.create_task(task_payload)
    task_id = create_res.json()["task"]["task_id"]

    # Delete
    delete_res = api.delete_task(task_id)
    assert delete_res.status_code == 200

    # Verify 404
    get_res = api.get_task(task_id)
    assert get_res.status_code == 404


def test_can_update_task(api, task_payload):
    # Setup: Create a task and extract ID using the injected task_payload
    create_response = api.create_task(task_payload)
    task_id = create_response.json()["task"]["task_id"]

    # Action: Update specific fields
    update_payload = {
        "user_id": task_payload["user_id"],
        "task_id": task_id,
        "content": "updated content",
        "is_done": True,
    }
    update_response = api.update_task(update_payload)

    # Assert: Verify response and data persistence
    assert update_response.status_code == 200

    task_data = api.get_task(task_id).json()
    assert task_data["content"] == update_payload["content"]
    assert task_data["is_done"] is True


def test_can_list_tasks(api, task_payload):
    # Setup: Create multiple tasks using the same user_id from the fixture
    num_tasks = 3
    for _ in range(num_tasks):
        api.create_task(task_payload)

    # Action: Retrieve list for that specific user
    list_response = api.list_tasks(task_payload["user_id"])

    # Assert: Verify the count
    assert list_response.status_code == 200
    data = list_response.json()
    assert len(data["tasks"]) == num_tasks