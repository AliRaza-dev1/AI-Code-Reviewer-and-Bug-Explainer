import requests
import json

code = """#include <iostream>
using namespace std;

int main() {
    cout << "Hello" << endl;
    return 0;
}"""

data = {'code': code, 'language': 'cpp'}
response = requests.post('http://127.0.0.1:8000/review', json=data, timeout=5)
print("Status Code:", response.status_code)
print("\nResponse:")
print(json.dumps(response.json(), indent=2))
