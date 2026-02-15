import json

import allure

from tests.conftest import BaseTest


class TestChapters(BaseTest):

    def test_get_chapter(self):
        chapter_id = "0D5wENdkdwbqlrHoaJ9g29"
        with allure.step("GET Chapter"):
            response = self.api_client.get(f"chapters/{chapter_id}")
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: GET Chapter"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"

    def test_get_several_chapters(self):
        chapters_id = "0IsXVP0JmcB2adSE338GkK,3ZXb8FKZGU0EHALYX6uCzU"
        with allure.step("GET Several Chapters"):
            response = self.api_client.get(f"chapters", f"ids={chapters_id}")
            data = response.json()
            # print(json.dumps(data, indent=4))
            with allure.step("Verify response: GET Several Chapters"):
                assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
                # assert response.elapsed.total_seconds() * 1000 < 400, "Response time exceeded 400ms"