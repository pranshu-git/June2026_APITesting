

import json


filepath = "/Users/pranshuyadav/Playwright_API/data_global.json"

with open(filepath, "r") as file:
    data = json.load(file)
    print(data)

    print(data["cName"])
    print(data["empid"])
    print(data["empname"])

    data["base_url"] = "https://grocery.click"

    with open(filepath, "w") as file:
        json.dump(data, file, indent=4)
