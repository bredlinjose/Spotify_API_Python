import allure

from tests.conftest import BaseTest

class TestGenres(BaseTest):
    def test_get_available_genre_seeds(self):
        with allure.step("GET available genre seeds"):
            response = self.api_client.get("recommendations/available-genre-seeds")
            assert response.status_code == 200, f"Expected 200 OK, got {response.status_code}"

            data = response.json()
            print("Available genre seeds:", data)

        with allure.step("Verify response structure"):
            assert "genres" in data, "'genres' key not found in response"
            assert isinstance(data["genres"], list), "'genres' should be a list"
            assert len(data["genres"]) > 0, "No genres found in response"