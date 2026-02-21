from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich import box
from datetime import datetime

console = Console()


def print_welcome():
    """Print a welcome banner when the app starts."""
    console.print(Panel(
        "[bold cyan]Welcome to TechFeed CLI[/bold cyan]\n"
        "[dim]Your distraction-free tech news dashboard[/dim]",
        border_style="cyan",
        padding=(1, 4),
    ))


def print_articles(articles, role):
    """
    Display a list of articles in a clean, readable format.
    
    - articles: list of article dicts from NewsAPI
    - role: the user's selected role (shown in the header)
    """
    if not articles:
        console.print("\n[yellow]No articles found. Try again later or check your API key.[/yellow]\n")
        return

    console.print(f"\n[bold green]📰 Latest news for: {role}[/bold green]\n")

    for i, article in enumerate(articles, start=1):
        title = article.get("title", "No title")
        source = article.get("source", {}).get("name", "Unknown source")
        description = article.get("description") or "No description available."
        url = article.get("url", "")
        published = article.get("publishedAt", "")

        # Format the date nicely (from ISO format like 2024-01-15T10:30:00Z)
        try:
            dt = datetime.strptime(published, "%Y-%m-%dT%H:%M:%SZ")
            published = dt.strftime("%b %d, %Y %I:%M %p")
        except:
            published = "Unknown date"

        # Print each article as a panel
        content = (
            f"[bold white]{i}. {title}[/bold white]\n"
            f"[dim]{source} • {published}[/dim]\n\n"
            f"{description}\n\n"
            f"[cyan underline]{url}[/cyan underline]"
        )
        console.print(Panel(content, border_style="dim", padding=(0, 2)))

    console.print()


def print_bookmarks(bookmarks):
    """Display saved bookmarks in a table."""
    if not bookmarks:
        console.print("\n[yellow]No bookmarks saved yet.[/yellow]\n")
        return

    table = Table(title="📌 Your Bookmarks", box=box.ROUNDED, border_style="cyan")
    table.add_column("#", style="dim", width=4)
    table.add_column("Title", style="bold white", max_width=50)
    table.add_column("Source", style="green", width=20)
    table.add_column("URL", style="cyan underline", max_width=40)

    for i, bookmark in enumerate(bookmarks):
        table.add_row(
            str(i + 1),
            bookmark.get("title", "No title"),
            bookmark.get("source", "Unknown"),
            bookmark.get("url", ""),
        )

    console.print()
    console.print(table)
    console.print()


def print_digest(articles, role):
    """Print a short daily digest — top 5 headlines only."""
    console.print(Panel(
        f"[bold yellow]☀️ Daily Digest — {role}[/bold yellow]",
        border_style="yellow",
    ))

    top5 = articles[:5]  # Only first 5

    if not top5:
        console.print("[yellow]No articles available for digest.[/yellow]\n")
        return

    for i, article in enumerate(top5, start=1):
        title = article.get("title", "No title")
        source = article.get("source", {}).get("name", "Unknown")
        console.print(f"  [bold cyan]{i}.[/bold cyan] {title} [dim]({source})[/dim]")

    console.print()


def print_success(message):
    console.print(f"[bold green]✅ {message}[/bold green]")


def print_error(message):
    console.print(f"[bold red]❌ {message}[/bold red]")


def print_info(message):
    console.print(f"[dim]{message}[/dim]")
