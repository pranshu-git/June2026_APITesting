import json

from playwright.sync_api import APIRequestContext
import pytest

filepath = "/Users/pranshuyadav/Playwright_API/google_data.json"
with open(filepath, "r") as file:
    data = json.load(file)
    key = data["key"]
    placeID = data["place_id"]
 
@pytest.mark.order(3) 
@pytest.mark.dependency(scope="session", name="update_place", depends=["create_add_place"])
def test_update_place(before_each_test: APIRequestContext):
    #request = playwright.request.new_context()
    updated_payload = {
        "place_id": placeID,
        "address": "29, side layout, cohen 09"
    }

    response = before_each_test.put(f"/maps/api/place/update/json",
                                     params=key,headers={"Content-Type": "application/json"}, data=updated_payload)

    print(f"Response status: {response.json}")

    assert response.status == 200


