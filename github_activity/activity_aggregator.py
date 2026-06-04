from collections import defaultdict

from .github_client import GithubClient, GithubEvent, GithubEventType


class ActivityAggregator:
    def __init__(self, username="JohnnyCage1337"):
        self.client = GithubClient(username)

    def generate_summary(self) -> list[str]:

        raw_events: list[GithubEvent] = self.client.fetch_data()

        self.events = defaultdict(list)
        for event in raw_events:
            self.events[(event.repo_name, event.event_type)].append(event)

        summary = []

        for (repo_name, event_type), event_list in self.events.items():
            count = len(event_list)

            match event_type:
                case GithubEventType.PUSH:
                    summary.append(f"- pushed {count} commit[s] to {repo_name}")
                case GithubEventType.GOLLUM:
                    summary.append(
                        f"- create or updated {count} time[s] wiki page in {repo_name}"
                    )
                case GithubEventType.PUBLIC:
                    summary.append(f"- make {repo_name} public")
                case GithubEventType.CREATE:
                    for event in event_list:
                        summary.append(
                            f"- create {event.payload['full_ref']} in {repo_name}"
                        )
                case GithubEventType.DELETE:
                    for event in event_list:
                        summary.append(
                            f"- create {event.payload['full_ref']} in {repo_name}"
                        )
                case _:
                    for event in event_list:
                        summary.append(
                            f"- {event.event_type.value} {event.payload.get('action')} in {repo_name}"
                        )

        return summary


if __name__ == "__main__":
    aa = ActivityAggregator()
    print(aa.generate_summary())
