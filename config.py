import json
import os

CONFIG_FILE = "config.json"


def load_config():
    """Load config from file. Returns empty dict if no config exists."""
    if not os.path.exists(CONFIG_FILE):
        return {}
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)


def save_config(api_key, role):
    """Save API key and selected role to config file."""
    config = {
        "api_key": api_key,
        "role": role,
    }
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)


def get_api_key():
    """Return the saved API key, or None if not set."""
    return load_config().get("api_key")


def get_saved_role():
    """Return the saved role, or None if not set."""
    return load_config().get("role")
