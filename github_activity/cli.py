import argparse
import os
from getpass import getpass

from .activity_aggregator import ActivityAggregator
from .config import get_config_path, load_dotenv, save_token_to_env


class CliResultViewer:
    def __init__(self, username):
        self.ag = ActivityAggregator(username)

    def print_result(self):
        events = self.ag.generate_summary()
        if events:
            for event in events:
                print(event)

    def run(self):
        self.print_result()

    def ensure_configured(self):
        """Verify or eventually load github token"""
        load_dotenv(get_config_path())
        token = os.getenv("GITHUB_TOKEN")

        if not token:
            print(
                "GITHUB Token not found. Github API will restrict calls to 60 per hour"
            )
            token = getpass(
                "Paste your Token(or press enter if you want to continue with TOKEN):"
            )

        if token:
            save_token_to_env(token)
            print("Token saved in .env file and load\n")
        else:
            print("Token not given.")


def main():
    parser = argparse.ArgumentParser(description="CLI Github User acitvity")

    parser.add_argument(
        "username",
        nargs="?",
        default="JohnnyCage1337",
        help="Github username (default: JohnnyCage1337)",
    )

    parser.add_argument("--config", action="store_true", help="Config API Token")

    args = parser.parse_args()

    try:
        load_dotenv(get_config_path())
        viewer = CliResultViewer(args.username)

        if args.config:
            viewer.ensure_configured()
        else:
            viewer.run()

    except Exception as e:
        print(f"Wystąpił błąd: {e}")


if __name__ == "__main__":
    main()
