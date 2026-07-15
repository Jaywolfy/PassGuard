"""Command-line interface for PassGuard."""

import click
from .core import PasswordManager


@click.group()
@click.version_option()
def cli():
    """PassGuard - Professional Password Manager."""
    pass


@cli.command()
@click.option(
    "--service",
    prompt="Service name",
    help="Name of the service (e.g., gmail, github)"
)
@click.option(
    "--username",
    prompt="Username",
    help="Username for the service"
)
@click.password_option(
    prompt="Password",
    help="Password to store"
)
def store(service: str, username: str, password: str) -> None:
    """Store a new password."""
    click.echo(f"Storing password for {username}@{service}...")
    # TODO: Implement password storage


@cli.command()
@click.option("--service", prompt="Service name", help="Service name")
@click.option("--username", prompt="Username", help="Username")
def retrieve(service: str, username: str) -> None:
    """Retrieve a stored password."""
    click.echo(f"Retrieving password for {username}@{service}...")
    # TODO: Implement password retrieval


@cli.command()
def list_services() -> None:
    """List all stored services."""
    click.echo("Listing all stored services...")
    # TODO: Implement listing


if __name__ == "__main__":
    cli()
