import json
import os

import allure

from tests.conftest import BaseTest
from utils.common_utils import Common_Utils


class TestUsers(BaseTest):
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json_file_path = os.path.join(project_root, 'test_data', 'playlist.json')
    test_data = Common_Utils.load_data(json_file_path)

    def test_get_current_user_profile(self):
        user_name = TestUsers.test_data["user_name"]
        user_id = TestUsers.test_data["user_id"]
        with allure.step("GET Current User Profile"):
            response = self.api_client.get(f"me")
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: GET Current User Profile"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert data["display_name"] == user_name
                assert data["id"] == user_id

    def test_get_user_top_items(self):
        items_type = "artists"
        with allure.step("Get User's Top Items"):
            response = self.api_client.get(f"me/top/{items_type}")
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: Get User's Top Items"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"

    def test_get_user_profile(self):
        user_name = TestUsers.test_data["user_name"]
        user_id = TestUsers.test_data["user_id"]
        with allure.step("GET User Profile"):
            response = self.api_client.get(f"users/{user_id}")
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: GET User Profile"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert data["display_name"] == user_name
                assert data["id"] == user_id

    def test_follow_playlist(self):
        playlist_id = TestUsers.test_data["patch_work_playlist"]
        payload = {
            "public": False
        }
        with allure.step("PUT Follow Playlist"):
            response = self.api_client.put(f"playlists/{playlist_id}/followers", payload)
            data = response.text
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: PUT Follow Playlist"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert data is ''

    def test_unfollow_playlist(self):
        playlist_id = TestUsers.test_data["patch_work_playlist"]
        with allure.step("DELETE Unfollow Playlist"):
            response = self.api_client.delete(f"playlists/{playlist_id}/followers")
            data = response.text
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: DELETE Unfollow Playlist"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert data is ''

    def test_get_followed_artists(self):
        with allure.step("GET Followed Artists"):
            response = self.api_client.get(f"me/following", "type=artist")
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: GET Followed Artists"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"

    def test_follow_artists(self):
        payload = {
            "ids": [
                "4zCH9qm4R2DADamUHMCa6O"
            ]
        }
        with allure.step("GET Followed Artists"):
            response = self.api_client.put(f"me/following", payload)
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: GET Followed Artists"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"

    def test_unfollow_artists(self):
        payload = {
            "ids": [
                "4zCH9qm4R2DADamUHMCa6O"
            ]
        }
        with allure.step("GET Followed Artists"):
            response = self.api_client.delete(f"me/following", payload)
            data = response.text
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: GET Followed Artists"):
                assert response.status_code == 204, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert data is ''

    def test_user_follows_artist(self):
        params = {
            "type": "artist",
            "ids": "4zCH9qm4R2DADamUHMCa6O"
        }
        with allure.step("GET Check If User Follows Artists or Users"):
            response = self.api_client.get(f"me/following/contains", params)
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: GET Check If User Follows Artists or Users"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"

                # Check: response is a list
                assert isinstance(data, list), f"Expected list but got {type(data).__name__}"
                # Check: first item is a boolean
                assert isinstance(data[0], bool), f"Expected boolean but got {type(data[0]).__name__}"

    def test_current_user_follows_artist(self):
        playlist_id = TestUsers.test_data["patch_work_playlist"]
        with allure.step("GET Check If Current User Follows Artists or Users"):
            response = self.api_client.get(f"playlists/{playlist_id}/followers/contains", "type=artist, ids=4zCH9qm4R2DADamUHMCa6O")
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: GET Check If Current User Follows Artists or Users"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"

                # Check: response is a list
                assert isinstance(data, list), f"Expected list but got {type(data).__name__}"
                # Check: first item is a boolean
                assert isinstance(data[0], bool), f"Expected boolean but got {type(data[0]).__name__}"
