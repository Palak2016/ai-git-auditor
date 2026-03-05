import typer
import sys
from rich import print

from git_utils import get_git_diff
from security_checker import scan_code
from ai_analyzer import analyze_code

app = typer.Typer()


@app.command()
def check():
    """
    Run AI audit on staged git changes.
    """

    print("[bold cyan]🔍 Running AI Code Audit...[/bold cyan]")

    # Step 1: Get git diff
    diff = get_git_diff()

    if not diff.strip():
        print("[yellow]⚠ No staged changes found[/yellow]")
        sys.exit(0)

    # Step 2: Run rule-based security checks
    issues = scan_code(diff)

    if issues:
        print("[bold red]❌ Issues detected[/bold red]")
        for issue in issues:
            print(f"[red]- {issue}[/red]")

        print("[bold red]Commit Blocked[/bold red]")
        sys.exit(1)

    # Step 3: Run AI analysis
    try:
        result = analyze_code(diff)

        print("[green]✅ AI analysis complete[/green]")

        commit_message = result.get("commit_message", "")
        allow_commit = result.get("allow_commit", True)
        ai_issues = result.get("issues", [])

        print("\n[bold]Suggested Commit Message:[/bold]")
        print(commit_message)

        if not allow_commit:
            print("[bold red]❌ Commit Blocked by AI[/bold red]")
            for issue in ai_issues:
                print(f"[red]- {issue}[/red]")
            sys.exit(1)

    except Exception as e:
        print(f"[red]AI analysis failed: {e}[/red]")
        sys.exit(1)

    print("[bold green]✔ Commit Allowed[/bold green]")
    sys.exit(0)


@app.command()
def install():
    """
    Install git pre-commit hook.
    """

    hook_path = ".git/hooks/pre-commit"

    hook_script = """#!/bin/bash
python auditor/main.py check
"""

    try:
        with open(hook_path, "w") as f:
            f.write(hook_script)

        print("[green]✔ Git hook installed successfully[/green]")

    except Exception as e:
        print(f"[red]Error installing hook: {e}[/red]")


if __name__ == "__main__":
    app()