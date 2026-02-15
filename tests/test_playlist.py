import json
import os

import allure

from tests.conftest import BaseTest
from utils.common_utils import Common_Utils


class TestPlaylist(BaseTest):
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json_file_path = os.path.join(project_root, 'test_data', 'playlist.json')
    test_data = Common_Utils.load_data(json_file_path)

    snapshot_id = None

    def test_get_playlist(self):
        playlist_id = TestPlaylist.test_data["playlist_id"]
        playlist_name = TestPlaylist.test_data["playlist_name"]
        # print("---------------", playlist_name, playlist_id, "---------------")
        with allure.step("GET playlists"):
            response = self.api_client.get(f"playlists/{playlist_id}")
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: GET playlists"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert data['id'] == playlist_id
                assert data['name'] == playlist_name

    def test_change_playlist_details(self):
        playlist_id = TestPlaylist.test_data["playlist_id"]
        timestamp = Common_Utils.generate_timestamp()
        playlist_name = f"Demo__{timestamp}"
        payload = {
            "name": playlist_name,
            "description": f"Playlist updated at {timestamp}",
            "public": False
        }
        Common_Utils.update_json_by_path(TestPlaylist.json_file_path, "playlist_name", playlist_name)
        with allure.step("Change Playlist Details"):
            response = self.api_client.put(f"playlists/{playlist_id}", payload)
            data = response.text

            with allure.step("Verify response: Change Playlist Details"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert data is ''

    def test_get_playlist_items(self):
        playlist_id = TestPlaylist.test_data["playlist_id"]
        playlist_name = TestPlaylist.test_data["playlist_name"]
        expected_track_ids = [
            TestPlaylist.test_data["track_id"][2]["on_the_floor"],
            TestPlaylist.test_data["track_id"][2]["idhazhin_oram"]
        ]
        # print("---------------", playlist_name, playlist_id, "---------------")
        with allure.step("GET playlists Items"):
            response = self.api_client.get(f"playlists/{playlist_id}/tracks")
            data = response.json()
            # print(json.dumps(data, indent=4))
            actual_track_ids = [item["track"]["id"] for item in data["items"]]
            with allure.step("Verify response: GET playlists Items"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert actual_track_ids == expected_track_ids, f"Track IDs don't match. Expected: {expected_track_ids}, Actual: {actual_track_ids}"

    def test_update_playlist_items(self):
        playlist_id = TestPlaylist.test_data["playlist_id"]
        payload = {
            "range_start": 1,
            "insert_before": 1,
            "range_length": 1
        }
        with allure.step("Update Playlist Items"):
            response = self.api_client.put(f"playlists/{playlist_id}/tracks", payload)
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: Update Playlist Items"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert 'snapshot_id' in data, "snapshot_id not found in response"
                # check it's not empty
                assert data['snapshot_id'], "snapshot_id is empty"

    def test_create_playlist(self):
        user_id = TestPlaylist.test_data["user_id"]
        timestamp = Common_Utils.generate_timestamp()
        payload = {
            "name": f"NewPlaylist__{timestamp}",
            "description": "New playlist description",
            "public": False
        }
        playlist_name = payload["name"]
        with allure.step("Verify response: Create playlists"):
            response = self.api_client.post(f"users/{user_id}/playlists", payload)
            with allure.step("Verify response: Create playlists"):
                assert response.status_code == 201, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                playlist_data = response.json()
                assert playlist_data["name"] == playlist_name
            Common_Utils.update_json_by_path(TestPlaylist.json_file_path, "new_playlist_id", playlist_data["id"])
            Common_Utils.update_json_by_path(TestPlaylist.json_file_path, "new_playlist_name", playlist_data["name"])
    def test_add_items_to_playlist(self):
        playlist_id = TestPlaylist.test_data["new_playlist_id"]
        payload = {
            "uris": [f"spotify:track:{TestPlaylist.test_data["track_id"][1]["manasilaayo"]}"],
            "position": 0
        }
        with allure.step("Add Items to Playlist"):
            response = self.api_client.post(f"playlists/{playlist_id}/tracks", payload)
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: Add Items to Playlist"):
                assert response.status_code == 201, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert 'snapshot_id' in data, "snapshot_id not found in response"
                # check it's not empty
                assert data['snapshot_id'], "snapshot_id is empty"
                snapshot_id = data['snapshot_id']

    def test_remove_playlist_items(self):
        playlist_id = TestPlaylist.test_data["new_playlist_id"]
        track_id = TestPlaylist.test_data["track_id"][1]["manasilaayo"]
        payload = {
            "tracks": [
                {
                    "uri": f"spotify:track:{track_id}"
                }
            ],
            "snapshot_id": TestPlaylist.snapshot_id
        }
        with allure.step("Remove Playlist Items"):
            response = self.api_client.delete(f"playlists/{playlist_id}/tracks", payload)
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: Remove Playlist Items"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert 'snapshot_id' in data, "snapshot_id not found in response"
                # check it's not empty
                assert data['snapshot_id'], "snapshot_id is empty"

    def test_get_current_user_playlist(self):
        user_name = TestPlaylist.test_data["user_name"]
        with allure.step("GET Current User's playlists"):
            response = self.api_client.get(f"me/playlists", params="limit=2")
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: GET Current User's playlists"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert data["items"][0]["owner"]["display_name"] == user_name
                assert data["items"][1]["owner"]["display_name"] == user_name

    def test_get_user_playlist(self):
        user_name = TestPlaylist.test_data["user_name"]
        user_id = TestPlaylist.test_data["user_id"]
        with allure.step("GET User's playlists"):
            response = self.api_client.get(f"users/{user_id}/playlists", params="limit=2")
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: GET User's playlists"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert data["items"][0]["owner"]["display_name"] == user_name
                assert data["items"][1]["owner"]["display_name"] == user_name

    def test_get_featured_playlists(self):
        with allure.step("Get Featured Playlists"):
            response = self.api_client.get(f"browse/featured-playlists")
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: Get Featured Playlists"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"

    def test_get_categories_playlists(self):
        categories_id = "dinner"
        with allure.step("Get Category's Playlists"):
            response = self.api_client.get(f"browse/categories/{categories_id}/playlists")
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: Get Category's Playlists"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"

    def test_get_playlist_cover_image(self):
        playlist_id = TestPlaylist.test_data["playlist_id"]
        with allure.step("Get Playlist Cover Image"):
            response = self.api_client.get(f"playlists/{playlist_id}/images")
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: Get Playlist Cover Image"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert data['url'], "url is empty"

    def test_add_custom_playlist_cover_image(self):
        playlist_id = TestPlaylist.test_data["new_playlist_id"]
        with allure.step("Add Custom Playlist Cover Image"):
            response = self.api_client.put(f"playlists/{playlist_id}/images")
            data = response.text
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: Add Custom Playlist Cover Image"):
                assert response.status_code == 202, f"Expected status code 202 but got {response.status_code}"
                # # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"
                assert data is ''

