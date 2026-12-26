def total(prices):
    """Add up the prices in the cart."""
    if not prices:
        return "0"
    amount = 0
    for price in prices:
        amount += price
    return amount
