#!/usr/bin/env python3
"""
Grepper — инструмент для поиска текста в файле или по URL.
"""

import sys
import os
import requests
from colorama import init, Fore, Style
import click

init(autoreset=True)

@click.command()
@click.argument("source")
@click.argument("pattern")
@click.option("--ignore-case", "-i", is_flag=True, help="Игнорировать регистр")
@click.option("--verbose", "-v", is_flag=True, help="Подробный вывод")
def main(source, pattern, ignore_case, verbose):
    """
    Ищет PATTERN в файле SOURCE или по URL (если source начинается с http:// или https://).
    """
    if verbose:
        print(f"{Fore.CYAN}Поиск '{pattern}' в {source}")

    if source.startswith(("http://", "https://")):
        try:
            response = requests.get(source, timeout=5)
            response.encoding = "utf-8"
            content = response.text
        except Exception as e:
            print(f"{Fore.RED}Ошибка загрузки URL: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        if not os.path.isfile(source):
            print(f"{Fore.RED}Файл не найден: {source}", file=sys.stderr)
            sys.exit(1)
        with open(source, "r", encoding="utf-8") as f:
            content = f.read()

    lines = content.splitlines()
    found = False
    for i, line in enumerate(lines, 1):
        line_to_check = line.lower() if ignore_case else line
        pattern_to_check = pattern.lower() if ignore_case else pattern
        if pattern_to_check in line_to_check:
            print(f"{Fore.GREEN}{i}:{Style.RESET_ALL} {line}")
            found = True

    if not found:
        print(f"{Fore.YELLOW}Совпадений не найдено.")
        sys.exit(1)

if __name__ == "__main__":
    main()