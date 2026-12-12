"""
Скрипт для смены имени и email автора во всей истории коммитов репозитория snippets_alina.

Использование:
    python update_git_author.py --name "Имя Фамилия" --email "email@example.com"
"""

import argparse
import subprocess
from pathlib import Path

REPO_DIR = Path(r"C:\Users\fer\PycharmProjects\snippets_alina")


def main():
    parser = argparse.ArgumentParser(description="Смена автора всех коммитов в snippets_alina")
    parser.add_argument("--name", required=True, help="Новое имя автора Git")
    parser.add_argument("--email", required=True, help="Новый email автора Git")
    args = parser.parse_args()

    subprocess.run(["git", "config", "--local", "user.name", args.name], cwd=REPO_DIR, check=True)
    subprocess.run(["git", "config", "--local", "user.email", args.email], cwd=REPO_DIR, check=True)

    env_filter = (
        f'export GIT_AUTHOR_NAME="{args.name}"; '
        f'export GIT_AUTHOR_EMAIL="{args.email}"; '
        f'export GIT_COMMITTER_NAME="{args.name}"; '
        f'export GIT_COMMITTER_EMAIL="{args.email}";'
    )
    subprocess.run(
        ["git", "filter-branch", "-f", "--env-filter", env_filter, "--", "--all"],
        cwd=REPO_DIR,
        check=True,
    )
    res = subprocess.run(
        ["git", "log", "--oneline", "--format=%h | %an | %ae | %ad | %s"],
        cwd=REPO_DIR,
        capture_output=True,
        text=True,
        check=True,
    )
    print(res.stdout)


if __name__ == "__main__":
    main()
