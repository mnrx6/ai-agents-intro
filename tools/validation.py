REQUIRED_SECTIONS = [
    "Topic",
    "Simple Explanation",
    "Key Concepts",
    "Example",
    "Practice Exercise",
    "Common Mistakes",
    "Review Comments",
    "Final Summary"
]


def validate_required_sections(markdown: str) -> dict:
    missing = []
    lines = [line.strip() for line in markdown.splitlines()]

    for section in REQUIRED_SECTIONS:
        if section == "Topic":
            heading = f"# {section}"
        else:
            heading = f"## {section}"

        if heading not in lines:
            missing.append(section)

    return {
        "valid": len(missing) == 0,
        "missing_sections": missing
    }