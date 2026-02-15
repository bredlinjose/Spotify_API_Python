import os
import allure

from tests.conftest import BaseTest
from utils.common_utils import Common_Utils

class TestAlbum(BaseTest):

    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json_file_path = os.path.join(project_root, 'test_data', 'albums.json')
    test_data = Common_Utils.load_data(json_file_path)

    def test_get_album(self):
        album_id = self.test_data["album_id"]
        album_name = self.test_data["album_name"]
        # market = self.test_data["market"]
        with allure.step("GET Album Details"):
            response = self.api_client.get(f"albums/{album_id}")
            data = response.json()
            print(data)

            with allure.step("Verify Album Details"):
                assert response.status_code == 200
                assert data['id'] == album_id
                assert data['name'] == album_name
                # assert market in data["available_markets"]

    def test_get_several_albums(self):
        album_ids = ",".join(self.test_data["album_ids"])
        # market = self.test_data["market"]
        with allure.step("GET Several Albums"):
            response = self.api_client.get(f"albums", params={"ids": album_ids})
            data = response.json()
            print(f"Different albums:{data}")

            with allure.step("Verify Multiple Albums Data"):
                assert response.status_code == 200
                assert len(data['albums']) == len(self.test_data["album_ids"])
                # for album in data["albums"]:
                #     assert market in album["available_markets"]

    def test_get_album_tracks(self):
        album_id = self.test_data["album_id"]
        with allure.step("GET Tracks from Album"):
            response = self.api_client.get(f"albums/{album_id}/tracks")
            data = response.json()
            print(f"Tracks in the album: {data}")

            with allure.step("Verify Tracks in Album"):
                assert response.status_code == 200
                assert "items" in data
                assert isinstance(data["items"], list)

    def test_get_users_saved_albums(self):
        with allure.step("GET User's Saved Albums"):
            response = self.api_client.get("me/albums")
            data = response.json()
            print(f"Users saved albums: {data}")
            with allure.step("Verify Saved Albums"):
                assert response.status_code == 200
                assert "items" in data

    def test_save_album_for_user(self):
        album_ids = [self.test_data["album_id"]]
        with allure.step("Save Album to User's Library"):
            response = self.api_client.put("me/albums", data={"ids": album_ids})
            with allure.step("Verify Album Save Response"):
                assert response.status_code == 200 or response.status_code == 201

    def test_remove_album_from_user(self):
        album_ids = [self.test_data["album_id"]]
        with allure.step("Remove Album from User's Library"):
            response = self.api_client.delete("me/albums", params={"ids": ",".join(album_ids)})

            with allure.step("Verify Album Removal Response"):
                assert response.status_code == 200 or response.status_code == 204

    def test_check_specific_albums_saved(self):
        album_ids = self.test_data["album_ids"]  # Getting the list from JSON

        with allure.step("Check if specific albums are saved in user's library"):
            response = self.api_client.get("me/albums/contains", params={"ids": ",".join(album_ids)})
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            data = response.json()
            print(f"Saved status for each album: {data}")

        with allure.step("Verify response contains boolean values for each album"):
            assert isinstance(data, list), "Response is not a list"
            assert all(isinstance(item, bool) for item in data), "Not all values are booleans"

    def test_get_new_releases(self):
        with allure.step("Get New Releases"):
            response = self.api_client.get("browse/new-releases")
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            data = response.json()
            print(f"New releases: {data}")

        with allure.step("Verify New Releases Response"):
            assert "albums" in data
            assert "items" in data["albums"]
            assert isinstance(data["albums"]["items"], list)














