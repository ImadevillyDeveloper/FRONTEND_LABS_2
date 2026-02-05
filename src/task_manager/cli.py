"""
cli.py - Простой интерфейс командной строки
"""

import click

@click.group()
def cli():
    """Умный менеджер задач через командную строки"""
    pass

@cli.command()
def hello():
    """Приветственное сообщение"""
    click.echo("Привет! Это Smart Task CLI")

def main():
    cli()

if __name__ == "__main__":
    main()