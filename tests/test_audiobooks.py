import os
import allure

from tests.conftest import BaseTest
from utils.common_utils import Common_Utils

class TestAudiobooks(BaseTest):

    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json_file_path = os.path.join(project_root, 'test_data', 'audiobooks.json')
    test_data = Common_Utils.load_data(json_file_path)

    def test_get_audiobook(self):
        audiobooks_id = self.test_data["audiobooks_id"]
        # audiobooks_name = self.test_data["audiobooks_name"]
        # market = self.test_data["market"]
        with allure.step("GET Audiobook Details"):
            response = self.api_client.get(f"audiobooks/{audiobooks_id}")
            data = response.json()
            print(f"Audiobooks details: {data}")

            with allure.step("Verify Audiobook Details"):
                assert response.status_code == 200
                assert data['id'] == audiobooks_id
                # assert data['name'] == audiobooks_name
                # assert market in data["available_markets"]

    def test_get_several_audiobooks(self):
        audiobooks_ids = ",".join(self.test_data["audiobooks_ids"])
        # market = self.test_data["market"]
        with allure.step("GET Several Audiobooks"):
            response = self.api_client.get(f"audiobooks", params={"ids": audiobooks_ids})
            data = response.json()
            print(f"Different audiobooks:{data}")

            with allure.step("Verify Multiple Audiobooks Data"):
                assert response.status_code == 200
                assert len(data['audiobooks']) == len(self.test_data["audiobooks_ids"])
                # for album in data["albums"]:
                #     assert market in album["available_markets"]

    def test_get_audiobook_chapters(self):
        audiobooks_id = self.test_data["audiobooks_id"]
        with allure.step("GET Audiobook chapters"):
            response = self.api_client.get(f"audiobooks/{audiobooks_id}/chapters")
            data = response.json()
            print(f"Chapters in the audiobook: {data}")

            with allure.step("Verify Chapters in Audiobook"):
                assert response.status_code == 200
                assert "items" in data
                assert isinstance(data["items"], list)


    def test_get_users_saved_audiobooks(self):
        with allure.step("GET User's Saved Audiobooks"):
            response = self.api_client.get("me/audiobooks")
            data = response.json()
            print(f"Users saved audiobooks: {data}")
            with allure.step("Verify Saved Audiobooks"):
                assert response.status_code == 200
                assert "items" in data

    def test_save_audiobooks_for_user(self):
        audiobooks_ids = [self.test_data["audiobooks_id"]]
        with allure.step("Save Audiobooks to User's Library"):
            response = self.api_client.put("me/audiobooks", data={"ids": audiobooks_ids})
            with allure.step("Verify Audiobooks Save Response"):
                assert response.status_code == 200 or response.status_code == 201

    def test_remove_audiobooks_from_user(self):
        audiobooks_ids = [self.test_data["audiobooks_id"]]
        with allure.step("Remove Audiobooks from User's Library"):
            response = self.api_client.delete("me/audiobooks", params={"ids": ",".join(audiobooks_ids)})

            with allure.step("Verify Audiobooks Removal Response"):
                assert response.status_code == 200 or response.status_code == 204

    def test_check_specific_audiobooks_saved(self):
        audiobooks_ids = self.test_data["audiobooks_ids"]  # Getting the list from JSON

        with allure.step("Check if specific audiobooks are saved in user's library"):
            response = self.api_client.get("me/audiobooks/contains", params={"ids": ",".join(audiobooks_ids)})
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            data = response.json()
            print(f"Saved status for each audiobooks: {data}")

        with allure.step("Verify response contains boolean values for each audiobooks"):
            assert isinstance(data, list), "Response is not a list"
            assert all(isinstance(item, bool) for item in data), "Not all values are booleans"

