import requests
from requests.auth import HTTPBasicAuth
import json

def print_hi():
    url = "http://localhost:8080/openelis/UpdateTestResult.do?ID=0&startingRecNo=1"

    payload = {
        "testResults": [
            {
                "testResultTest": "Chloride",
                "testResultGroup": "",
                "testResultFlags": "",
                "testResultType": "",
                "testResultValue": "",
                "isAbnormal": "N",
                "testResultSignificantDigits": "",
                "testResultQuantLimit": "",
                "testResultContLevel": "",
                "testResultScriptlet": ""
            }
        ]
    }

    data = json.dumps(payload)

    username = "admin"
    password = "adminADMIN!"

    response = requests.post(url, headers={"Content-Type": "application/json"},
                             auth=HTTPBasicAuth(username, password),
                             data=data)

    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

if __name__ == '__main__':
    print_hi()

