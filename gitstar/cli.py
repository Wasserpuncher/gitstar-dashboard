"""GitStar CLI - Command Line Interface"""

import typer
from typing import Optional
from rich.console import Console
from .github_client import GitHubClient
from . import display

app = typer.Typer(help="🚀 GitStar Dashboard - GitHub Analytics in your Terminal")
console = Console()


def validate_username(username: str) -> bool:
    """Validate GitHub username format."""
    return len(username) > 0 and len(username) <= 39


@app.command()
def profile(
    username: str = typer.Argument(..., help="GitHub username"),
    token: Optional[str] = typer.Option(None, "--token", help="GitHub API token"),
):
    """Display detailed GitHub profile information."""
    if not validate_username(username):
        display.display_error("Invalid username format")
        raise typer.Exit()

    try:
        display.display_loading()
        client = GitHubClient(token)
        user = client.get_user(username)
        console.print()
        display.display_profile(user)
    except Exception as e:
        display.display_error(str(e))
        raise typer.Exit()


@app.command()
def repos(
    username: str = typer.Argument(..., help="GitHub username"),
    limit: int = typer.Option(10, "--limit", "-l", help="Number of repos to show"),
    token: Optional[str] = typer.Option(None, "--token", help="GitHub API token"),
):
    """Display user's top repositories."""
    if not validate_username(username):
        display.display_error("Invalid username format")
        raise typer.Exit()

    try:
        display.display_loading()
        client = GitHubClient(token)
        user_repos = client.get_user_repos(username, sort="stars")
        console.print()
        display.display_profile(client.get_user(username))
        display.display_repos_table(user_repos, limit=limit)
        display.display_language_stats(user_repos)
        display.display_stats_summary(client.get_user(username), user_repos)
    except Exception as e:
        display.display_error(str(e))
        raise typer.Exit()


@app.command()
def trending(
    language: Optional[str] = typer.Option(None, "--language", "-l", help="Filter by language"),
    token: Optional[str] = typer.Option(None, "--token", help="GitHub API token"),
):
    """Display trending repositories."""
    try:
        display.display_loading()
        client = GitHubClient(token)
        trending_repos = client.get_trending_repos(language=language or "")
        console.print()
        display.display_trending_repos(trending_repos)
    except Exception as e:
        display.display_error(str(e))
        raise typer.Exit()


@app.command()
def compare(
    username1: str = typer.Argument(..., help="First GitHub username"),
    username2: str = typer.Argument(..., help="Second GitHub username"),
    token: Optional[str] = typer.Option(None, "--token", help="GitHub API token"),
):
    """Compare two GitHub users."""
    if not validate_username(username1) or not validate_username(username2):
        display.display_error("Invalid username format")
        raise typer.Exit()

    try:
        display.display_loading()
        client = GitHubClient(token)
        user1, user2 = client.compare_users(username1, username2)
        console.print()
        display.display_comparison(user1, user2)
    except Exception as e:
        display.display_error(str(e))
        raise typer.Exit()


@app.command()
def search(
    query: str = typer.Argument(..., help="Search query"),
    token: Optional[str] = typer.Option(None, "--token", help="GitHub API token"),
):
    """Search for GitHub users."""
    try:
        display.display_loading()
        client = GitHubClient(token)
        users = client.search_users(query)
        console.print()

        if not users:
            console.print("[yellow]No users found[/yellow]")
            return

        from rich.table import Table
        table = Table(title="[bold]Search Results[/bold]", border_style="cyan")
        table.add_column("Username", style="bright_blue")
        table.add_column("Name", style="cyan")
        table.add_column("Followers", justify="right", style="yellow")
        table.add_column("Profile", style="dim")

        for user in users[:10]:
            table.add_row(
                f"[link={user['html_url']}]{user['login']}[/link]",
                user.get("name", "N/A"),
                str(user.get("followers", 0)),
                user.get("bio", "No bio")[:30] or "N/A"
            )

        console.print(table)
    except Exception as e:
        display.display_error(str(e))
        raise typer.Exit()


@app.command()
def rate_limit(
    token: Optional[str] = typer.Option(None, "--token", help="GitHub API token"),
):
    """Check GitHub API rate limit status."""
    try:
        client = GitHubClient(token)
        limits = client.get_rate_limit()
        core = limits["resources"]["core"]

        from rich.table import Table
        table = Table(title="[bold]Rate Limit Status[/bold]", border_style="yellow")
        table.add_column("Metric", style="white")
        table.add_column("Value", justify="right", style="cyan")

        table.add_row("Remaining", str(core["remaining"]))
        table.add_row("Limit", str(core["limit"]))
        table.add_row("Reset Time", f"{core['reset']}")

        console.print(table)
    except Exception as e:
        display.display_error(str(e))
        raise typer.Exit()


@app.callback()
def main(
    version: Optional[bool] = typer.Option(
        None,
        "--version",
        "-v",
        help="Show version",
        is_eager=True,
    ),
):
    """GitStar Dashboard - GitHub Analytics in your Terminal"""
    if version:
        from . import __version__
        console.print(f"GitStar Dashboard v{__version__}")
        raise typer.Exit()


if __name__ == "__main__":
    app()
