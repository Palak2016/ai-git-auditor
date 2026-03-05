import subprocess


def get_git_diff():
    """
    Get staged git diff safely
    """

    try:
        result = subprocess.run(
            ["git", "diff", "--cached"],
            capture_output=True,
            text=True,
            encoding="utf-8",   # FIX encoding issue
            errors="ignore"     # ignore invalid characters
        )

        return result.stdout or ""

    except Exception as e:
        print(f"Git diff error: {e}")
        return ""