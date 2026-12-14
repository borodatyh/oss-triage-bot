import os
import logging
from src.triage import process_issue
from src.pr_analyzer import process_pull_request

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def main():
    """Dispatches execution based on GitHub event type."""
    event_name = os.environ.get("GITHUB_EVENT_NAME", "")
    repo_name = os.environ.get("GITHUB_REPOSITORY")
    model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")

    if not repo_name:
        logging.error("GITHUB_REPOSITORY is not set.")
        return

    if "issues" in event_name:
        issue_number = os.environ.get("ISSUE_NUMBER")
        if issue_number:
            process_issue(repo_name, int(issue_number))
        else:
            logging.error("ISSUE_NUMBER is missing for issue event.")
    elif "pull_request" in event_name:
        pr_number = os.environ.get("PR_NUMBER")
        if pr_number:
            process_pull_request(repo_name, int(pr_number), model=model)
        else:
            logging.error("PR_NUMBER is missing for pull_request event.")
    else:
        logging.info(f"Unsupported event type: {event_name}")


if __name__ == "__main__":
    main()
