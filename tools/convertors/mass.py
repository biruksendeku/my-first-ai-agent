from smolagents import tool


@tool
def kg_to_lb(amount: float) -> float:
    """Get the pound equivalent of a mass given in kilo-gram"""
    kg_per_lb = 2.20462
    try:
        pound_result = amount * kg_per_lb
    except ValueError as err:
        return f"Value Error: {err}"
    except Exception as err:
        return f"Unexpected Error: {err}"
    else:
        return pound_result


@tool
def lb_to_kg(amount: float) -> float:
    """Get the kilo-gram equivalent of a mass given in pound"""
    lb_per_kg = 0.45359237
    try:
        kg_result = amount * lb_per_kg
    except ValueError as err:
        return f"Value Error: {err}"
    except Exception as err:
        return f"Unexpected Error: {err}"
    else:
        return kg_result
