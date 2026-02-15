import os
import allure

from tests.conftest import BaseTest
from utils.common_utils import Common_Utils

class TestCategory(BaseTest):

    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json_file_path = os.path.join(project_root, 'test_data', 'categories.json')
    test_data = Common_Utils.load_data(json_file_path)

    def test_get_several_browse_categories(self):
        with allure.step("GET several browse categories"):
            response = self.api_client.get("browse/categories")
            assert response.status_code == 200, f"Expected 200 OK, got {response.status_code}"
            data = response.json()
            print("Browse categories response:", data)

        with allure.step("Verify response structure"):
            assert "categories" in data, "'categories' key not found"
            assert "items" in data["categories"], "'items' key not found in 'categories'"
            assert isinstance(data["categories"]["items"], list), "'items' should be a list"

    def test_get_single_category(self):
        category_id = self.test_data["category_id"]

        with allure.step(f"GET details of category: {category_id}"):
            response = self.api_client.get(f"browse/categories/{category_id}")
            data = response.json()
            print(f"Category response: {data}")

        with allure.step("Verify category details"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            assert data['id'] == category_id, f"Expected category ID '{category_id}', got '{data['id']}'"
            assert "name" in data, "Category 'name' not found in response"
