import os
import allure

from tests.conftest import BaseTest
from utils.common_utils import Common_Utils

class TestArtists(BaseTest):

    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json_file_path = os.path.join(project_root, 'test_data', 'artists.json')
    test_data = Common_Utils.load_data(json_file_path)

    def test_get_artist(self):
        artists_id = self.test_data["artists_id"]
        artists_name = self.test_data["artists_name"]
        # market = self.test_data["market"]
        with allure.step("GET Artists Details"):
            response = self.api_client.get(f"artists/{artists_id}")
            data = response.json()
            print(f"Artists details: {data}")

            with allure.step("Verify Artists Details"):
                assert response.status_code == 200
                assert data['id'] == artists_id
                assert data['name'] == artists_name
                # assert market in data["available_markets"]

    def test_get_several_artists(self):
        artists_ids = ",".join(self.test_data["artists_ids"])
        # market = self.test_data["market"]
        with allure.step("GET Several Artists"):
            response = self.api_client.get(f"artists", params={"ids": artists_ids})
            data = response.json()
            print(f"Different artists: {data}")

            with allure.step("Verify Multiple Artists Data"):
                assert response.status_code == 200
                assert len(data['artists']) == len(self.test_data["artists_ids"])
                # for album in data["albums"]:
                #     assert market in album["available_markets"]

    def test_get_artist_albums(self):
        artists_id = self.test_data["artists_id"]
        with allure.step("GET albums of the given artist"):
            response = self.api_client.get(f"artists/{artists_id}/albums")
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            data = response.json()
            print(f"Albums fetched for artist {artists_id}: {data}")
            assert "items" in data
            assert isinstance(data["items"], list)


    def test_get_artists_top_tracks(self):
        artists_id = self.test_data["artists_id"]
        with allure.step("GET top tracks of the given artist"):
            response = self.api_client.get(f"artists/{artists_id}/top-tracks")
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            data = response.json()
            print(f"Top tracks fetched for artist {artists_id}: {data}")


    def test_get_artists_related_artists(self):
        artists_id = self.test_data["artists_id"]
        with allure.step("GET artist's related artists"):
            response = self.api_client.get(f"artists/{artists_id}/related-artists")
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            data = response.json()
            print(f"artists fetched for related artists{artists_id}: {data}")


