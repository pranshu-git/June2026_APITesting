import json

from playwright.sync_api import APIRequestContext
import pytest

filepath = "/Users/pranshuyadav/Playwright_API/google_data.json"
with open(filepath, "r") as file:
    data = json.load(file)
    key = data["key"]
 
@pytest.mark.order(1)
@pytest.mark.dependency(scope="session", name="create_add_place")
def test__add_place(before_each_test: APIRequestContext):
    #request = playwright.request.new_context()
    payload = {
        "location": {
            "lat": -38.383494,
            "lng": 33.427362
        },
        "accuracy": 50,
        "name": "Frontline house",
        "phone_number": "(+91) 983 893 3937",
        "address": "29, side layout, cohen 09",
        "types": [
            "shoe park",
            "shop"
        ],
        "website": "http://google.com",
        "language": "French-IN"
    }

    response = before_each_test.post(f"/maps/api/place/add/json",
                                     params=key,headers={"Content-Type": "application/json"}, data=payload)

    print(f"Response status: {response.status}")
    assert response.status == 200
    assert response.json()["status"] == "OK"

    data["place_id"] = response.json()["place_id"]

    with open(filepath, "w") as file:
        json.dump(data, file, indent=4)


