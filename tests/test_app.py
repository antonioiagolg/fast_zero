from http import HTTPStatus

from fastapi.testclient import TestClient

from fast_zero.app import app


def test_app_root():
    """
    This is a triple A test definition:
        - Arrange
        - Act
        - Assert
    """
    # Arrange - prepare environment to test
    client = TestClient(app)
    # Act - Perform the action which the result will be checked
    response = client.get('/')
    # Assert - Check the results with the expected state
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'hello world'}
