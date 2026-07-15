def shipping_cost(weight_kg: float, is_member: bool, destination: str) -> float:
    """
    Compute shipping cost per rules.

    - weight_kg must be >=0 and <=100
    - destination is 'domestic' or 'international'
    - base fee: domestic 5.00, international 15.00
    - weight fee: domestic 1.25/kg, international 3.50/kg
    - members get 10% discount on total (base+weight)
    - round to 2 decimals
    """
    # validate
    if not isinstance(weight_kg, (int, float)):
        raise ValueError("weight must be a number")
    if weight_kg < 0 or weight_kg > 100:
        raise ValueError("weight must be between 0 and 100")
    if destination not in ("domestic", "international"):
        raise ValueError("destination must be 'domestic' or 'international'")

    if destination == "domestic":
        base = 5.00
        per_kg = 1.25
    else:
        base = 15.00
        per_kg = 3.50

    total = base + per_kg * weight_kg
    if is_member:
        total *= 0.9
    # round to 2 decimals using default Python rounding behavior
    return round(total, 2)
