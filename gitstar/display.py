"""Display and Visualization Components"""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.columns import Columns
from rich.bar import Bar
from rich.layout import Layout
from datetime import datetime
from typing import Dict, List, Optional


console = Console()


def display_profile(user: Dict) -> None:
    """Display user profile in beautiful format"""

    # Main info
    bio_text = user.get('bio') or 'No bio'
    location_text = user.get('location') or 'Unknown location'

    name = Text(user.get("name", user["login"]), style="bold cyan")
    bio = Text(bio_text, style="dim")
    login = Text(f"@{user['login']}", style="blue")
    profile_info = f"""
[bold cyan]{user.get('name', user['login'])}[/bold cyan] [blue]@{user['login']}[/blue]
[yellow]{bio_text}[/yellow]
[dim]{location_text}[/dim]
    """

    # Stats
    stats_table = Table(show_header=False, box=None)
    stats_table.add_row("[green]Repos[/green]", str(user.get("public_repos", 0)))
    stats_table.add_row("[cyan]Followers[/cyan]", str(user.get("followers", 0)))
    stats_table.add_row("[magenta]Following[/magenta]", str(user.get("following", 0)))
    stats_table.add_row("[yellow]Gists[/yellow]", str(user.get("public_gists", 0)))

    if user.get("company"):
        stats_table.add_row("[blue]Company[/blue]", user["company"])
    if user.get("blog"):
        stats_table.add_row("[purple]Website[/purple]", user["blog"])

    # Metrics
    metrics_table = Table(show_header=False, box=None)
    metrics_table.add_row("[green]Created[/green]", user.get("created_at", "N/A")[:10])
    metrics_table.add_row("[green]Updated[/green]", user.get("updated_at", "N/A")[:10])
    if user.get("hireable"):
        metrics_table.add_row("[green]✓[/green] Hireable", "Yes")

    # Display panels
    console.print(Panel(profile_info, title="[bold]GitHub Profile[/bold]", border_style="cyan"))
    console.print()

    columns = Columns([stats_table, metrics_table], equal=True, expand=True)
    console.print(columns)
    console.print()


def display_repos_table(repos: List[Dict], limit: int = 10) -> None:
    """Display repositories in table format"""

    table = Table(title="[bold]Top Repositories[/bold]", border_style="cyan")
    table.add_column("Repository", style="bright_blue", no_wrap=False)
    table.add_column("Stars", justify="right", style="yellow")
    table.add_column("Forks", justify="right", style="green")
    table.add_column("Language", style="magenta")
    table.add_column("Description", style="dim", no_wrap=False)

    for repo in repos[:limit]:
        lang = repo.get("language", "N/A")
        desc = repo.get("description", "")[:40] or "No description"

        table.add_row(
            f"[link={repo['html_url']}]{repo['name']}[/link]",
            str(repo.get("stargazers_count", 0)),
            str(repo.get("forks_count", 0)),
            lang if lang else "-",
            desc
        )

    console.print(table)
    console.print()


def display_language_stats(repos: List[Dict]) -> None:
    """Display programming language statistics"""

    languages = {}
    for repo in repos:
        lang = repo.get("language")
        if lang:
            languages[lang] = languages.get(lang, 0) + 1

    if not languages:
        console.print("[yellow]No language data available[/yellow]")
        return

    # Sort by frequency
    sorted_langs = sorted(languages.items(), key=lambda x: x[1], reverse=True)

    table = Table(title="[bold]Languages Used[/bold]", border_style="magenta")
    table.add_column("Language", style="bright_cyan")
    table.add_column("Repositories", justify="right", style="yellow")
    table.add_column("Percentage", justify="right", style="green")

    total = sum(count for _, count in sorted_langs)

    for lang, count in sorted_langs[:10]:
        percentage = (count / total) * 100
        table.add_row(
            lang,
            str(count),
            f"{percentage:.1f}%"
        )

    console.print(table)
    console.print()


def display_trending_repos(repos: List[Dict]) -> None:
    """Display trending repositories"""

    table = Table(title="[bold]Trending Repositories[/bold]", border_style="yellow")
    table.add_column("Repository", style="bright_blue", no_wrap=False)
    table.add_column("Stars", justify="right", style="yellow")
    table.add_column("Owner", style="cyan")
    table.add_column("Language", style="magenta")

    for idx, repo in enumerate(repos[:15], 1):
        owner = repo["owner"]["login"]
        lang = repo.get("language", "N/A")

        table.add_row(
            f"{idx}. [link={repo['html_url']}]{repo['name']}[/link]",
            str(repo.get("stargazers_count", 0)),
            owner,
            lang if lang else "-"
        )

    console.print(table)
    console.print()


def display_comparison(user1: Dict, user2: Dict) -> None:
    """Compare two GitHub users"""

    table = Table(title="[bold]User Comparison[/bold]", border_style="cyan")
    table.add_column("Metric", style="white")
    table.add_column(f"{user1['login']}", style="bright_blue", justify="right")
    table.add_column(f"{user2['login']}", style="bright_green", justify="right")

    metrics = [
        ("Name", user1.get("name", "N/A"), user2.get("name", "N/A")),
        ("Repositories", user1.get("public_repos", 0), user2.get("public_repos", 0)),
        ("Followers", user1.get("followers", 0), user2.get("followers", 0)),
        ("Following", user1.get("following", 0), user2.get("following", 0)),
        ("Gists", user1.get("public_gists", 0), user2.get("public_gists", 0)),
        ("Location", user1.get("location", "N/A"), user2.get("location", "N/A")),
        ("Company", user1.get("company", "N/A"), user2.get("company", "N/A")),
    ]

    for metric, val1, val2 in metrics:
        # Color the higher value
        if isinstance(val1, int) and isinstance(val2, int):
            color1 = "green" if val1 >= val2 else "dim"
            color2 = "green" if val2 >= val1 else "dim"
            table.add_row(metric, f"[{color1}]{val1}[/{color1}]", f"[{color2}]{val2}[/{color2}]")
        else:
            table.add_row(metric, str(val1), str(val2))

    console.print(table)
    console.print()


def display_stats_summary(user: Dict, repos: List[Dict]) -> None:
    """Display summary statistics"""

    total_stars = sum(r.get("stargazers_count", 0) for r in repos)
    total_forks = sum(r.get("forks_count", 0) for r in repos)
    avg_stars = total_stars / len(repos) if repos else 0

    # Create info panels
    info_text = f"""
[bold yellow]Total Stars:[/bold yellow] {total_stars}
[bold cyan]Total Forks:[/bold cyan] {total_forks}
[bold magenta]Average Stars/Repo:[/bold magenta] {avg_stars:.1f}
[bold green]Repository Count:[/bold green] {len(repos)}
    """

    console.print(Panel(info_text, title="[bold]Statistics[/bold]", border_style="yellow"))
    console.print()


def display_error(message: str) -> None:
    """Display error message"""
    console.print(f"[bold red][ERROR][/bold red] {message}")


def display_loading() -> None:
    """Display loading message"""
    console.print("[cyan]Loading GitHub data...[/cyan]")


def display_success(message: str) -> None:
    """Display success message"""
    console.print(f"[bold green]✓[/bold green] {message}")
