from smolagents import tool


@tool
def calorie_to_kj(amount: float) -> float:
    kj_per_calorie = 4.18
    """Get the kilo-joule equivalent for a given calorie"""
    try:
        res = amount * kj_per_calorie
    except ValueError as err:
        return f"Value Error: {err}"
    except Exception as err:
        return f"Unexpected Error: {err}"
    else:
        return res
