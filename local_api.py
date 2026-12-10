import json

import requests

# Send a GET request
r = requests.get("http://127.0.0.1:8000")

# Print the status code.
print(f"Status Code: {r.status_code}")

# Print the welcome message.
print(f"Results: {json.loads(r.text)['Message']}")


data = {
    "age": 37,
    "workclass": "Private",
    "fnlgt": 178356,
    "education": "HS-grad",
    "education-num": 10,
    "marital-status": "Married-civ-spouse",
    "occupation": "Prof-specialty",
    "relationship": "Husband",
    "race": "White",
    "sex": "Male",
    "capital-gain": 0,
    "capital-loss": 0,
    "hours-per-week": 40,
    "native-country": "United-States",
}

# Send a POST request using the data above.
r = requests.post("http://127.0.0.1:8000/data/", json=data)

# Print the status code.
print(f"Status Code: {r.status_code}")

# Print the prediction result.
print(f"Results: {json.loads(r.text)['result']}")
