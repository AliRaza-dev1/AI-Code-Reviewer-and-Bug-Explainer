import requests
import json

# Test with Python code that has detectable issues
code_python = """
from os import *

def check_value(x):
    if x == None:
        return True
"""

print("Testing Python code with detectable patterns:")
data = {'code': code_python, 'language': 'python'}
response = requests.post('http://127.0.0.1:8000/review', json=data, timeout=5)
result = response.json()
print(f"Status: {response.status_code}")
print(f"Summary: {result['summary']}")
print(f"Issues found: {len(result['issues'])}")
for issue in result['issues']:
    print(f"  - Severity: {issue['severity']}")
    print(f"    Issue: {issue['description']}")

print("\n" + "="*50 + "\n")

# Test with C++ code with detectable issues
code_cpp = """
#include <iostream>
using namespace std;

int main() {
    for(int i = 0; i < 10; i++) {
        cout << i << endl;
    }
}
"""

print("Testing C++ code with detectable patterns:")
data = {'code': code_cpp, 'language': 'cpp'}
response = requests.post('http://127.0.0.1:8000/review', json=data, timeout=5)
result = response.json()
print(f"Status: {response.status_code}")
print(f"Summary: {result['summary']}")
print(f"Issues found: {len(result['issues'])}")
for issue in result['issues']:
    print(f"  - Severity: {issue['severity']}")
    print(f"    Issue: {issue['description']}")
