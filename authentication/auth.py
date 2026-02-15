import os
import json
import time
import requests
from dotenv import load_dotenv
from requests import RequestException

load_dotenv()


class AuthManager:
    """Handles authentication and token management for Spotify API."""
    def __init__(self):
        self.client_id = os.getenv("CLIENT_ID")
        self.client_secret = os.getenv("CLIENT_SECRET")
        self.token_file = os.path.join(os.path.dirname(__file__), "../tokens.json")
        if not all([self.client_id, self.client_secret]):
            raise ValueError("CLIENT_ID and CLIENT_SECRET must be set in environment variables")

    def load_tokens(self):
        """Load tokens from JSON file."""
        try:
            if os.path.exists(self.token_file):
                with open(self.token_file, "r") as f:
                    return json.load(f)
            return {}
        except (IOError, json.JSONDecodeError) as e:
            raise RuntimeError(f"Failed to load tokens: {str(e)}")

    def save_tokens(self, tokens):
        """Save tokens to JSON file."""
        try:
            with open(self.token_file, "w") as f:
                json.dump(tokens, f, indent=2)
        except IOError as e:
            raise RuntimeError(f"Failed to save tokens: {str(e)}")

    def refresh_access_token(self, refresh_token: str):
        """Refresh expired access token using refresh token."""
        tokens = self.load_tokens()

        if not tokens.get("token_url"):
            raise ValueError("Token URL is missing in tokens.json")

        data = {
            "grant_type": "refresh_token",
            "refresh_token": refresh_token,
            "client_id": self.client_id,
            "client_secret": self.client_secret
        }

        try:
            response = requests.post(tokens["token_url"], data=data)
            response.raise_for_status()
            return response.json()
        except RequestException as e:
            raise RuntimeError(f"Token refresh failed: {str(e)}")

    def get_valid_access_token(self) -> str:
        """Get a valid access token, refreshing if expired."""
        tokens = self.load_tokens()

        if not tokens or "refresh_token" not in tokens:
            raise ValueError("tokens.json missing or invalid. Provide refresh_token first.")

        if time.time() > tokens.get("expiry_time", 0):
            # print("Access token expired. Refreshing...")
            new_data = self.refresh_access_token(tokens["refresh_token"])
            tokens.update({
                "access_token": new_data["access_token"],
                "expiry_time": time.time() + new_data.get("expires_in", 3600)
            })
            self.save_tokens(tokens)
        else:
            # print("Access token is valid.")
            pass

        return tokens["access_token"]
