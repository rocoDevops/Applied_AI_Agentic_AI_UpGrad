def is_valid_isbn13(isbn):
    """
    Validate a 13-digit ISBN (ISBN-13).

    Accepts digits with optional spaces or hyphens (e.g. "978-3-16-148410-0").
    Empty, None, wrong length, non-digit, or failed check-digit values
    return False instead of raising.

    Args:
        isbn: Candidate ISBN as str (other types are coerced to str when possible).

    Returns:
        bool: True if the value is a valid ISBN-13, otherwise False.
    """
    # Missing / empty input is invalid, not an exception.
    if isbn is None:
        return False

    # Coerce numbers like 9783161484100; reject types we cannot stringify usefully.
    try:
        raw = str(isbn).strip()
    except Exception:
        return False

    if not raw:
        return False

    # Publishers often format ISBN-13 with hyphens or spaces.
    digits = raw.replace("-", "").replace(" ", "")

    # ISBN-13 must be exactly 13 numeric characters.
    if len(digits) != 13 or not digits.isdigit():
        return False

    # Check digit: alternate weights 1 and 3 on the first 12 digits.
    # check = (10 - (sum % 10)) % 10 must match the 13th digit.
    weighted_sum = 0
    for index, char in enumerate(digits[:12]):
        weight = 1 if index % 2 == 0 else 3
        weighted_sum += int(char) * weight

    expected_check = (10 - (weighted_sum % 10)) % 10
    actual_check = int(digits[12])

    return expected_check == actual_check
