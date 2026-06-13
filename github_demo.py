from utils.logger import setup_logger
from api_utils.github_api import GitHubAPI
from utils.helpers import save_json

logger = setup_logger()

github = GitHubAPI()

logger.info(
    "Fetching repositories..."
)

repos = github.get_user_repos(
    "octocat"
)

logger.info(
    save_json(
        repos,
        "repos.json"
    )
)

logger.info(
    f"Total repositories: {len(repos)}"
)