import re

def parse_active_image_version(output: str) -> str | None:
    """
    Extracts the version number from the Active-image section.

    Args:
        output (str): Full CLI output as a string.

    Returns:
        str: Version string (e.g., "4.0.0.93") or None if not found.
    """
    
    # Find the "Active-image" section and capture the version from the next lines
    match = re.search(
        r"^Active-image:.*?\n\s+Version:\s+([0-9.]+)\n", output, re.IGNORECASE | re.MULTILINE)

    return match.group(1).strip() if match else None