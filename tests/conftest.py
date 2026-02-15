import os

import allure
import pytest
from datetime import datetime
from authentication.auth import AuthManager
from utils.api_utils import ApiUtils
from utils.common_utils import Common_Utils

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    """Configure pytest HTML report."""
    report_dir = "./reports/html-report"
    now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    config.option.htmlpath = f"{report_dir}/report_{now}.html"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Add Allure attachments for failed tests."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        # Add screenshot or other attachments here if needed
        allure.attach(
            name="Failure Details",
            body=f"Test {item.nodeid} failed with error: {report.longrepr}",
            attachment_type=allure.attachment_type.TEXT
        )

@pytest.fixture(scope="session")
def spotify_token():
    """Fixture to provide valid Spotify access token."""
    with allure.step("Getting Spotify access token"):
        auth_manager = AuthManager()
        token = auth_manager.get_valid_access_token()
        allure.attach(
            name="Access Token Info",
            body=f"Token obtained at: {datetime.now()}",
            attachment_type=allure.attachment_type.TEXT
        )
        return token

# @pytest.fixture(scope="session")
# def user_test_data():
#     yaml_file_path = os.path.join(project_root, 'test_data', 'demo_yaml.yaml')
#     return Common_Utils.load_data(yaml_file_path)
#
# @pytest.fixture(scope="session")
# def config_data():
#     json_file_path = os.path.join(project_root, 'test_data', 'demo_json.json')
#     return Common_Utils.load_data(json_file_path)

@pytest.fixture(scope="session")
def api_client(spotify_token):
    """Fixture to provide API client with authentication."""
    with allure.step("Initializing API client"):
        client = ApiUtils(token=spotify_token)
        allure.attach(
            name="API Client Config",
            body=f"Base URL: {client.BASE_URL}\nHeaders: {client.headers}",
            attachment_type=allure.attachment_type.JSON
        )
        return client


class BaseTest:
    """Base test class with API client injection."""
    api_client: ApiUtils

    @pytest.fixture(autouse=True)
    def inject_api_client(self, api_client: ApiUtils):
        """Inject API client into test class."""
        self.api_client = api_client
        allure.dynamic.description("API Client injected into test class")
