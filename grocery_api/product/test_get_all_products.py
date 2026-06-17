import json

from playwright.sync_api import APIRequestContext
import pytest

filepath = "/Users/pranshuyadav/Playwright_API/data_global.json"
with open(filepath, "r") as file:
    data = json.load(file)
    baseuri = data["base_url"]

    @pytest.mark.order(3)
    def test_products(before_each_test: APIRequestContext):
        response = before_each_test.get(f"/products",
                               params={
                                   "category" : "candy",
                                   "results" : 2,
                                   "available" :"true"
                               })

        assert response.status == 200
        response_json = response.json()
        print(json.dumps(response_json, indent =4))

