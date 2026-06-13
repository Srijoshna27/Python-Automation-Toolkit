import requests


class GitHubAPI:

    def get_user_repos(self, username):

        url = f"https://api.github.com/users/{username}/repos"

        response = requests.get(url)

        if response.status_code == 200:
            return response.json()

        raise Exception(
            f"GitHub API Error: {response.status_code}"
        )