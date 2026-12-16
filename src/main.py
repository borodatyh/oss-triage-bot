import os
import logging
from src.triage import process_issue
from src.pr_analyzer import process_pull_request, collect_pr_files
from src.security_check import audit_diff, format_security_report
from github import Github

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def process_pr_with_security(repo_name: str, pr_number: int, model: str = "gpt-4o-mini"):
    """Runs PR context analysis and security diff check, then posts combined comments."""
    try:
        github_client = Github(os.environ.get("GITHUB_TOKEN"))
        repo = github_client.get_repo(repo_name)
        pr = repo.get_pull(pr_number)

        logging.info(f"Processing PR #{pr_number} with security check in {repo_name}")

        files_summary = collect_pr_files(pr)

        # 1. Standard PR context comment
        process_pull_request(repo_name, pr_number, model=model)

        # 2. Security diff audit comment
        if files_summary.strip():
            security_result = audit_diff(files_summary, model=model)
            security_comment = format_security_report(security_result)
            pr.create_issue_comment(security_comment)
            logging.info("Successfully posted security audit comment.")
        else:
            logging.info("No file diffs to audit for security.")

    except Exception as e:
        logging.error(f"Failed to process PR #{pr_number} with security check: {e}")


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
            process_pr_with_security(repo_name, int(pr_number), model=model)
        else:
            logging.error("PR_NUMBER is missing for pull_request event.")
    else:
        logging.info(f"Unsupported event type: {event_name}")


if __name__ == "__main__":
    main()
