import os
from pathlib import Path


def load_dotenv(env_path):
    """Loads .env file to enviroment variables."""
    if not env_path.exists():
        return

    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip()

            if (value.startswith('"') and value.endswith('"')) or (
                value.startswith("'") and value.endswith("'")
            ):
                value = value[1:-1]

            os.environ[key] = value


def get_config_path():
    """Return .env path"""
    current_file = Path(__file__).resolve()

    return current_file.parent.parent / ".env"


def save_token_to_env(token):
    """Save and load env to enviroment."""
    env_path = get_config_path()
    with open(env_path, "w", encoding="utf-8") as f:
        f.write(f"GITHUB_TOKEN={token}\n")
    os.environ["GITHUB_TOKEN"] = token
