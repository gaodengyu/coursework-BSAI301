import re


def parse_score(text: str) -> int:
    """
    Extract an integer score from text according to specification.
    - Accept strings like "42", "  42 ", "Score: 42", "points=42;"
    - Return the extracted integer score
    - Reject missing numbers, negative scores, scores above 100, floats
    """
    if not isinstance(text, str):
        raise TypeError("text must be a str")

    # if there's a float present, reject immediately
    if re.search(r"-?\d+\.\d+", text):
        raise ValueError("floats are not allowed")

    # look for an integer (allow negative sign)
    m = re.search(r"-?\d+", text)
    if not m:
        raise ValueError("no integer score found")

    value = int(m.group(0))
    if value < 0:
        raise ValueError("score must be non-negative")
    if value > 100:
        raise ValueError("score cannot exceed 100")
    return value
