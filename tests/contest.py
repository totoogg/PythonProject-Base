import pytest
from faker import Faker
fake = Faker()

@pytest.fixture
def mock_request_get(mocker):
    mock_get = mocker.patch('requests.get', autospec=True)