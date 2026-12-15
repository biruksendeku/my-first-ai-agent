from smolagents import tool


@tool
def usd_to_birr(amount: float) -> float:
    birr_per_usd = 187
    """Get the Ethiopian Birr equivalent for a given money amount in USD."""
    try:
        birr_result = amount * birr_per_usd
    except ValueError as err:
        return f"Value Error: {err}"
    except Exception as err:
        return f"Unexpected Error: {err}"
    else:
        return birr_result


@tool
def birr_to_usd(amount: float) -> float:
    usd_per_birr = 0.0053476
    """Get the USD equivalent for a given money amount in Ethiopian Birr."""
    try:
        usd_result = amount * usd_per_birr
    except ValueError as err:
        return f"Value Error: {err}"
    except Exception as err:
        return f"Unexpected Error: {err}"
    else:
        return usd_result
