import requests
import json

# Test with Python code
code_python = """
def calculate_sum(numbers):
    total = 0
    for i in range(len(numbers)):
        total = total + numbers[i]
    return total
"""

print("Testing Python code:")
data = {'code': code_python, 'language': 'python'}
response = requests.post('http://127.0.0.1:8000/review', json=data, timeout=5)
result = response.json()
print(f"Status: {response.status_code}")
print(f"Summary: {result['summary']}")
print(f"Issues found: {len(result['issues'])}")
for issue in result['issues']:
    print(f"  - {issue['description']}")

print("\n" + "="*50 + "\n")

# Test with JavaScript code
code_js = """
var x = 10;
if (x == 10) {
    console.log('equal');
}
"""

print("Testing JavaScript code:")
data = {'code': code_js, 'language': 'javascript'}
response = requests.post('http://127.0.0.1:8000/review', json=data, timeout=5)
result = response.json()
print(f"Status: {response.status_code}")
print(f"Summary: {result['summary']}")
print(f"Issues found: {len(result['issues'])}")
for issue in result['issues']:
    print(f"  - {issue['description']}")
