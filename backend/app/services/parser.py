import re

pattern = re.compile(
    r"(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2})\s+(INFO|WARNING|ERROR|DEBUG)\s+(.*)"
)

def parse_logs(text):
    parsed = []

    for line in text.splitlines():
        print("LINE:", line)      # Debug

        match = pattern.match(line)

        if match:
            print("MATCH FOUND")  # Debug

            parsed.append({
                "timestamp": match.group(1),
                "level": match.group(2),
                "message": match.group(3)
            })

    print(parsed)                 # Debug
    return parsed

def get_error_messages(entries):
    return [
        entry["message"]
        for entry in entries
        if entry["level"] in ["ERROR", "CRITICAL", "FATAL"]
    ]
    
def get_top_errors(errors, limit=3):
    seen = set()
    unique_errors = []

    for error in errors:
        error = error.strip()

        if error not in seen:
            seen.add(error)
            unique_errors.append(error)

        if len(unique_errors) == limit:
            break

    return unique_errors