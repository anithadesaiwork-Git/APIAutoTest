import pytest
import uuid
from todo_api import TodoAPI

@pytest.fixture
def api():
    """Provides an instance of the TodoAPI class."""
    return TodoAPI()

@pytest.fixture
def task_payload():
    """Generates a fresh, unique task payload."""
    user_id = f"test_user_{uuid.uuid4().hex}"
    content = f"test_content_{uuid.uuid4().hex}"
    return {
        "content": content,
        "user_id": user_id,
        "is_done": False,
    }