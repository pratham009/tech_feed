"""
TechFeed CLI - Your personalized, distraction-free tech news dashboard.

Run this file with: python main.py
"""

from rich.console import Console
from rich.prompt import Prompt, Confirm
import sys

import feeds
import bookmarks
import display
import config

console = Console()


def select_role():
    """Let the user pick their role from a numbered list."""
    roles = feeds.get_roles()

    console.print("\n[bold cyan]Choose your role:[/bold cyan]")
    for i, role in enumerate(roles, start=1):
        console.print(f"  [cyan]{i}.[/cyan] {role}")

    while True:
        choice = Prompt.ask("\nEnter number")
        if choice.isdigit() and 1 <= int(choice) <= len(roles):
            return roles[int(choice) - 1]
        console.print("[red]Invalid choice. Please enter a valid number.[/red]")


def setup():
    """
    First-time setup: ask user for API key and role.
    These are saved to config.json so you don't have to re-enter them.
    """
    console.print("\n[bold yellow]⚙️  First-time Setup[/bold yellow]")
    console.print("[dim]You only need to do this once. Settings are saved locally.[/dim]\n")

    console.print("To get a free API key:")
    console.print("  1. Go to [cyan underline]https://newsapi.org[/cyan underline]")
    console.print("  2. Click 'Get API Key' and sign up (it's free)")
    console.print("  3. Copy your API key and paste it below\n")

    api_key = Prompt.ask("62c3be5fd0c947e68546fdf3be39681e")
    role = select_role()

    config.save_config(api_key, role)
    display.print_success(f"Setup complete! Role set to: {role}")
    return api_key, role


def show_menu():
    """Display the main menu and return the user's choice."""
    console.print("\n[bold]What do you want to do?[/bold]")
    console.print("  [cyan]1.[/cyan] Browse latest news")
    console.print("  [cyan]2.[/cyan] View daily digest (top 5 headlines)")
    console.print("  [cyan]3.[/cyan] View my bookmarks")
    console.print("  [cyan]4.[/cyan] Change my role")
    console.print("  [cyan]5.[/cyan] Exit")

    return Prompt.ask("\nChoose an option", choices=["1", "2", "3", "4", "5"])


def browse_news(api_key, role):
    """Fetch and display news, then offer bookmarking."""
    display.print_info("Fetching latest articles...")
    articles = feeds.fetch_news(role, api_key, max_articles=10)
    display.print_articles(articles, role)

    if not articles:
        return

    # Ask if user wants to bookmark any article
    if Confirm.ask("Would you like to bookmark an article?"):
        while True:
            choice = Prompt.ask("Enter article number to bookmark (or 0 to cancel)")

            if not choice.isdigit():
                console.print("[red]Please enter a number.[/red]")
                continue

            idx = int(choice) - 1  # Convert to 0-based index

            if int(choice) == 0:
                break
            elif 0 <= idx < len(articles):
                saved = bookmarks.save_bookmark(articles[idx])
                if saved:
                    display.print_success("Article bookmarked!")
                else:
                    display.print_info("This article is already in your bookmarks.")
                break
            else:
                console.print("[red]Invalid number. Try again.[/red]")


def view_bookmarks():
    """Show bookmarks and offer option to delete one."""
    saved = bookmarks.load_bookmarks()
    display.print_bookmarks(saved)

    if saved and Confirm.ask("Would you like to delete a bookmark?"):
        choice = Prompt.ask("Enter bookmark number to delete (or 0 to cancel)")
        if choice.isdigit() and int(choice) > 0:
            deleted = bookmarks.delete_bookmark(int(choice) - 1)
            if deleted:
                display.print_success("Bookmark removed.")
            else:
                display.print_error("Invalid number.")


def main():
    """Main app loop."""
    display.print_welcome()

    # Load saved config
    api_key = config.get_api_key()
    role = config.get_saved_role()

    # If no config found, run setup
    if not api_key or not role:
        api_key, role = setup()

    console.print(f"\n[dim]Logged in as:[/dim] [bold green]{role}[/bold green]")

    # Main loop — keep showing menu until user exits
    while True:
        choice = show_menu()

        if choice == "1":
            browse_news(api_key, role)

        elif choice == "2":
            display.print_info("Fetching articles for your digest...")
            articles = feeds.fetch_news(role, api_key, max_articles=10)
            display.print_digest(articles, role)

        elif choice == "3":
            view_bookmarks()

        elif choice == "4":
            role = select_role()
            config.save_config(api_key, role)
            display.print_success(f"Role updated to: {role}")

        elif choice == "5":
            console.print("\n[bold cyan]👋 Goodbye! Stay curious.[/bold cyan]\n")
            sys.exit(0)


# This makes sure main() only runs when you execute this file directly
if __name__ == "__main__":
    main()
