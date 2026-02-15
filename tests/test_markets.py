import allure
from tests.conftest import BaseTest

class TestMarkets(BaseTest):

    def test_get_available_markets(self):
        with allure.step("GET available markets"):
            response = self.api_client.get("markets")
            assert response.status_code == 200, f"Expected 200 OK, got {response.status_code}"

            data = response.json()
            print("Available markets:", data)

        with allure.step("Verify response structure"):
            assert "markets" in data, "'markets' key not found in response"
            assert isinstance(data["markets"], list), "'markets' should be a list"
            assert len(data["markets"]) > 0, "No markets found in response"
