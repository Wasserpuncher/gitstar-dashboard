from unittest.mock import Mock

import pytest

from gitstar.github_client import GitHubClient


def test_rank_after_reading_all_pages():
    client = GitHubClient()
    first = [{"stargazers_count": 1} for _ in range(100)]
    winner = {"stargazers_count": 12, "description": None}
    client._get = Mock(side_effect=[first, [winner]])

    repos = client.get_user_repos("example")

    assert len(repos) == 101
    assert repos[0] is winner
    assert sum(repo["stargazers_count"] for repo in repos) == 112
    calls = [call.kwargs["params"] for call in client._get.call_args_list]
    assert [params["page"] for params in calls] == [1, 2]
    assert all(params["sort"] == "full_name" for params in calls)


def test_later_page_failure_does_not_return_partial_totals():
    client = GitHubClient()
    client._get = Mock(side_effect=[[{}] * 100, RuntimeError("unavailable")])

    with pytest.raises(RuntimeError, match="unavailable"):
        client.get_user_repos("example")
