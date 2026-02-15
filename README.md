# 🎧 Spotify API Automation Framework

![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![pytest](https://img.shields.io/badge/pytest-tested-green)
![Allure](https://img.shields.io/badge/report-allure-orange)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

---

## 📌 Overview

This framework automates the testing of **Spotify REST APIs** using:

- ✅ `pytest` for test execution  
- 🌐 `requests` for HTTP communication  
- 📊 `allure` and `pytest-html` for rich reporting

🔐 Supports dynamic token handling, reusable test utilities, and detailed playlist feature validation.

---

## 🗂️ Framework Structure

```bash
Spotify_API_Python/
├── authentication/
│   └── auth.py               # Manages Spotify OAuth2 token
├── reports/
│   ├── allure-report/        # Static HTML report from Allure
│   ├── allure-result/        # Raw result data
│   └── html-report/          # pytest-html generated report
├── test-data/                # For future test payloads or CSVs
├── tests/
│   ├── conftest.py           # Fixtures, BaseTest class, and reporting setup
│   └── test_playlist.py      # End-to-end playlist tests
├── utils/
│   └── api_utils.py          # HTTP utility methods (GET, POST, etc.)
├── .env                      # CLIENT_ID, CLIENT_SECRET storage
├── token.json                # Stores current tokens and expiry
├── pytest.ini                # Pytest config options
├── requirement.txt           # Dependencies
├── run_tests.py              # (Optional) CLI test runner
└── venv/                     # Virtual environment
```

---

## 🔐 Authentication (auth.py)

### Class: AuthManager
Handles token generation, storage, refresh, and expiration logic.

#### Key Methods

- __init()__ → Loads client credentials and token file path

- __load_tokens()__ → Reads tokens from token.json

- __save_tokens()__ → Writes refreshed tokens

- __refresh_access_token(refresh_token)__ → Refreshes token via Spotify endpoint

- __get_valid_access_token()__ → Checks expiration and refreshes if needed

---

## ⚙️ Fixtures & Hooks (conftest.py)
### 🔧 Fixtures:
- __spotify_token__: Loads a valid token from AuthManager

- __api_client__: Returns a configured ApiUtils client with token headers

### 🧪 Hooks:
- __pytest_configure()__: Generates timestamped HTML reports

- __pytest_runtest_makereport()__: Attaches failure details to Allure

### Base Class:
Injects api_client automatically to all test classes.

## 🔧 HTTP Utility Wrapper (api_utils.py)
### Class: ApiUtils

Centralized methods for interacting with the Spotify Web API.

### Supported Methods:
- #### get(endpoint, params=None)

- #### post(endpoint, data, params=None)

- #### put(endpoint, data, params=None)

- #### delete(endpoint, data=None, params=None)

### 📌 Features:

- Token-based Authorization headers

- Pretty debug output on failure

- JSON handling

---

## Playlist API Test Flow (test_playlist.py)

### Class: TestSpotifyAPI
Implements a full end-to-end flow to validate playlist functionality:

## Test Flow

| 🧪 Test Function                              | 📝 Description                                                | 🔗 Endpoint                                   |
|----------------------------------------------|--------------------------------------------------------------|-----------------------------------------------|
| `test_get_user_profile()`                    | Fetch user profile and validate display name                 | `GET /me`                                     |
| `test_create_playlist()`                     | Create a new playlist for the user                           | `POST /users/{user_id}/playlists`            |
| `test_get_playlist_details()`                | Get playlist details to verify creation                      | `GET /playlists/{playlist_id}`               |
| `test_add_tracks_to_playlist()`              | Add tracks to the created playlist                           | `POST /playlists/{playlist_id}/tracks`       |
| `test_verify_playlist_tracks()`              | Verify if the added tracks exist in the playlist             | `GET /playlists/{playlist_id}/tracks`        |
| `test_remove_track_from_the_playlist()`      | Remove a track from the playlist                             | `DELETE /playlists/{playlist_id}/tracks`     |
| `test_verify_playlist_after_removing_item()` | Confirm removed track is no longer in the playlist           | `GET /playlists/{playlist_id}/tracks`        |
| `test_unfollow_playlist()`                   | Unfollow (delete) the playlist                               | `DELETE /playlists/{playlist_id}/followers`  |

---

## ⚙️ Configuration
### .env Example
```bash
CLIENT_ID=your_spotify_client_id
CLIENT_SECRET=your_spotify_client_secret
```

### pytest.ini Example
```bash
[pytest]
addopts = --maxfail=3 --disable-warnings -v --html=reports/html-report/report.html --self-contained-html
```
### requirement.txt
```bash
pytest
requests
pytest-html
python-dotenv
allure-pytest
```
### token.json Format
```bash
{
  "redirect_url": "https://www.getpostman.com/oauth2/callback",
  "token_url": "https://accounts.spotify.com/api/token",
  "scope": "scope required",
  "access_token": "your token",
  "refresh_token": "your refresh token",
  "expiry_time": 1715080000
}
```

## 📊 Reporting
- __pytest-html__: reports/html-report/report.html
- __allure__: allure generate reports/allure-result -o reports/allure-report --clean

--- 

## 🏁 Conclusion
This Spotify API automation framework offers:

- ✅ Modular test architecture
- 🔐 Secure token management
- 🔁 Reusable API utilities
- 📈 Enhanced reporting for visibility
- ⚙️ CI/CD ready structure
