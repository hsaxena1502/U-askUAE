import json

def load_test_data():
    with open("test-data.json", "r", encoding="utf-8") as f:
        return json.load(f)
