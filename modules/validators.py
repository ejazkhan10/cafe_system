def validate_positive_float(raw: str) -> float | None:
    """
    It will attempt to convert value into float, if faulty value then throw error

    """
    try:
        value = float(raw.strip())
        if value <= 0:
            return None
        return value
    except ValueError:
        return None


def validate_positive_int(raw: str) -> int | None:
    """
    It will attempt to convert value into integer, if faulty value then throw error.

    """
    try:
        value = int(raw.strip())
        if value < 0:
            return None
        return value
    except ValueError:
        return None
    

def validate_name(raw: str) -> str | None:
    """
    It will convert incoming input into string, stripping whitespaces
    """
    cleaned = raw.strip()
    return cleaned if cleaned else None