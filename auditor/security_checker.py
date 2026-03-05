def scan_code(diff):

    issues = []

    secret_keywords = ["password", "api_key", "secret", "token"]
    debug_patterns = ["print(", "console.log", "debugger"]

    current_file = "unknown"
    line_number = 0

    lines = diff.split("\n")

    for line in lines:

        if line.startswith("+++ b/"):
            current_file = line.replace("+++ b/", "")
            line_number = 0
            continue

        # ignore virtual environment
        if current_file.startswith("venv/"):
            continue

        # ignore auditor tool itself
        if current_file.startswith("auditor/"):
            continue

        if line.startswith("+") and not line.startswith("+++"):
            line_number += 1
            code_line = line[1:]

            lower_line = code_line.lower()

            for word in secret_keywords:
                if word in lower_line:
                    issues.append(
                        f"{current_file}:{line_number} → Possible secret detected: {word}"
                    )

            for pattern in debug_patterns:
                if pattern in code_line:
                    issues.append(
                        f"{current_file}:{line_number} → Debug statement detected: {pattern}"
                    )

    return issues