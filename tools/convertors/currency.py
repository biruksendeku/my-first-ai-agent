from smolagents import tool


@tool
def usd_to_birr(amount: float) -> float:
    current_exchange_rate = 187
    """Get the Ethiopian Birr equivalent of USD."""
    try:
        res = amount * current_exchange_rate
    except ValueError as err:
        return f"Value Error: {err}"
    except Exception as err:
        return f"Unexpected Error: {err}"
    else:
        return res
