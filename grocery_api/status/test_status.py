import json

from playwright.sync_api import APIRequestContext
import pytest

#filepath = "/Users/pranshuyadav/Playwright_API/data_global.json"
#with open(filepath, "r") as file:
    #data = json.load(file)
    #baseuri = data["base_url"]
@pytest.mark.order(1)  
def test_status(before_each_test: APIRequestContext):
    #request = playwright.request.new_context()
    response = before_each_test.get(f"/status",headers={"Content-Type": "application/json"})
    status_code= response.status
    print(f"Response status: {response.status}")
    assert response.status == 200

    print(response.json())
    assert response.json()["status"] == "UP"
    print("----Response Headers -----")
    print(response.headers)
    #request.dispose()