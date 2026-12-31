"""CLI-приветствие на базе typer."""

import typer
import pyfiglet

from rich import print

def main(
    name: str,
    lastname: str = typer.Option("", help="Фамилия пользователя."),
    
    # --formal / -f переключает регистр обращения на официальный
    formal: bool = typer.Option(False, "--formal", "-f", help="Использовать формальное приветствие."),
):
    """
    Приветствует пользователя по имени
    """

    if formal:
        print(f"Добрый день, [bold cyan]{name} {lastname}[/bold cyan]! :wave:")
    else:
        print(f"Привет, [bold cyan]{name}[/bold cyan]! :wave:")

    banner = pyfiglet.figlet_format("How are you?")
    print(f"[bold cyan]{banner}[/bold cyan]")

if __name__ == "__main__":
    typer.run(main)

