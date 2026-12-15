from smolagents import tool


@tool
def kg_to_lb(amount: float) -> float:
    """Get the pound equivalent of a mass given in kilo-gram"""
    kg_per_lb = 2.20462
    try:
        res = amount * kg_per_lb
    except ValueError as err:
        return f"Value Error: {err}"
    except Exception as err:
        return f"Unexpected Error: {err}"
    else:
        return res
