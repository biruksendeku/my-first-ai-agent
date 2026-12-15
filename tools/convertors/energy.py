from smolagents import tool


@tool
def calorie_to_joule(amount: float) -> float:
    joule_per_calorie = 4.18
    """Get the joule equivalent for energy given in calorie"""
    try:
        joule_result = amount * joule_per_calorie
    except ValueError as err:
        return f"Value Error: {err}"
    except Exception as err:
        return f"Unexpected Error: {err}"
    else:
        return joule_result


@tool
def joule_to_calorie(amount: float) -> float:
    calorie_per_joule = 0.239
    """Get the calorie equivalent for energy given in joule"""
    try:
        calorie_result = amount * calorie_per_joule
    except ValueError as err:
        return f"Value Error: {err}"
    except Exception as err:
        return f"Unexpected Error: {err}"
    else:
        return calorie_result
