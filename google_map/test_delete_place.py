import json

from playwright.sync_api import APIRequestContext
import pytest

filepath = "/Users/pranshuyadav/Playwright_API/google_data.json"
with open(filepath, "r") as file:
    data = json.load(file)
    key = data["key"]
    place_id = data["place_id"]

@pytest.mark.order(4)
@pytest.mark.dependency(scope="session",depends=["update_place"])
def test_delete_place(before_each_test: APIRequestContext):
    #request = playwright.request.new_context()

    payload = {
        "place_id": place_id
    }
    response = before_each_test.post(f"/maps/api/place/delete/json",
                                      params={"key": key}, headers={"Content-Type": "application/json"}, data=payload)

    print(f"Response status: {response.status}")
    assert response.status == 200

    print(response.json())