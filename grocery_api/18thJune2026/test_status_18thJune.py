from playwright.sync_api import APIRequestContext


def test_status_18thJune(before_each_test: APIRequestContext):
    """GET /status using the `before_each_test` fixture which sets `base_url`.

    Asserts the response status is 200.
    """
    response = before_each_test.get("/status")
    print("Response status:", response.status)
    assert response.status == 200
