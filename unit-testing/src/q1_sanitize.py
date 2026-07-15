import re


def sanitize_username(username: str) -> str:
    """
    Return a sanitized username according to the assignment spec.

    Specification
    -------------
    1. Be lowercase
    2. Replace spaces with a single underscore `_`
    3. Remove any character that is not:
       - a-z
       - 0-9
       - underscore `_`
    4. Collapse consecutive underscores to a single underscore
    5. Strip leading/trailing underscores
    6. If the result is empty, return "user"
    """
    if username is None or not isinstance(username, str):
        raise TypeError("username must be a str")

    # convert to lowercase
    result = username.lower()
    # replace spaces with underscore
    result = re.sub(r"\s+", "_", result)
    # remove invalid characters
    result = re.sub(r"[^a-z0-9_]+", "", result)
    # collapse consecutive underscores
    result = re.sub(r"_+", "_", result)
    # strip leading/trailing underscores
    result = result.strip("_")
    if result == "":
        return "user"
    return result
