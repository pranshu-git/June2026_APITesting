import json 


from playwright.sync_api import Playwright  
import pytest

filepath = "/Users/pranshuyadav/Playwright_API/data_global.json"

@pytest.fixture(scope="function")
def before_each_test(playwright:Playwright):
    #Load the global data from the JSON file
    with open(filepath, "r") as file:
        data = json.load(file)
    request= playwright.request.new_context(base_url=data["base_url"])
    yield request #provide the request context to the test 
    request.dispose() #dispose of the request context after each test