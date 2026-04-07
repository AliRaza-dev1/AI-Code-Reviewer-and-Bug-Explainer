import requests
import json

code = 'def hello():\n    print("test")'
response = requests.post('http://127.0.0.1:8000/detect-language', json={'code': code})
print("Status:", response.status_code)
print("Response:")
print(json.dumps(response.json(), indent=2))
