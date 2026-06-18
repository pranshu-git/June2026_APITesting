import json

from playwright.sync_api import APIRequestContext
import pytest

filepath = "/Users/pranshuyadav/Playwright_API/google_data.json"
with open(filepath, "r") as file:
    data = json.load(file)
    key = data["key"]
    place_id = data["place_id"]

@pytest.mark.order(2)
@pytest.mark.dependency(scope="session", name="get_place", depends=["create_add_place"])
def test_status(before_each_test: APIRequestContext):
    #request = playwright.request.new_context()
    response = before_each_test.get(f"/maps/api/place/get/json",
                                     params={"key": key, "place_id": place_id},headers={"Content-Type": "application/json"})

    print(f"Response status: {response.status}")
    assert response.status == 200

    print(response.json())