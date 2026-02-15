import requests
from requests import Response

class ApiUtils:
    BASE_URL = "https://api.spotify.com/v1"

    def __init__(self, token=None):
        self.headers = {
            "Content-Type": "application/json"
        }
        if token:
            self.headers["Authorization"] = f"Bearer {token}"

    def get(self, endpoint, params=None):
        url = f"{self.BASE_URL}/{endpoint}"
        # print("URL:", url)
        response = requests.get(url, headers=self.headers, params=params)
        if response.status_code != 200:
            print(f"[ERROR] GET {url} failed with status {response.status_code}")
            print(f"Response: {response.text}")
        return response

    def post(self, endpoint, data, params=None):
        url = f"{self.BASE_URL}/{endpoint}"
        # print("URL:", url)
        response = requests.post(url, headers=self.headers, json=data, params=params)
        if response.status_code not in [200, 201]:
            print(f"[ERROR] POST {url} failed with status {response.status_code}")
            print(f"Response: {response.text}")
        return response

    def put(self, endpoint, data, params=None):
        url = f"{self.BASE_URL}/{endpoint}"
        # print("URL:", url)
        response = requests.put(url, headers=self.headers, json=data, params=params)
        if response.status_code != 200:
            print(f"[ERROR] PUT {url} failed with status {response.status_code}")
            print(f"Response: {response.text}")
        return response

    def delete(self, endpoint, data=None, params=None):
        url = f"{self.BASE_URL}/{endpoint}"
        # print("URL:", url)
        response = requests.delete(url, headers=self.headers, json=data, params=params)
        if response.status_code != 200:
            print(f"[ERROR] DELETE {url} failed with status {response.status_code}")
            print(f"Response: {response.text}")
        return response

    # def verify_the_status_message(self, response: Response, status_code):
    #     actual_status_code = response.status_code
    #     return actual_status_code == status_code, f"Expected status code {status_code} but got {actual_status_code}"
    #
    # def verify_the_response_time(self, response: Response, response_time):
    #     actual_response_time = response.elapsed.total_seconds() * 1000
    #     return actual_response_time < response_time, f"Response time exceeded {response}ms"
    #
    # def verify_the_response_body_is_empty(self, response: Response):
    #     return response.text == "", "Expected response body to be empty"
    #
    # def verify_the_response_body_is_not_empty(self, response: Response):
    #     return response.text != "", "Expected response body to be not empty"
    #
    # def verify_the_response_body_contains_the_key(self, response: Response, key):
    #     return key in response.json()
    #
    # def verify_the_response_body_contains_the_value(self, response: Response, value, path=None):
    #     data = response.json()
    #     return data[path] == value
    #
    # def verify_the_response_body_contains_the_list_of_values(self, response: Response, expected_list, path):
    #     pass
