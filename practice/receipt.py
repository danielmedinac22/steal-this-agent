def receipt(items):
    """Text of the receipt. items is a list of (name, price)."""
    lines = [f"{name}  {price:.2f}" for name, price in items]
    lines.append(f"Total  {sum(price for _, price in items):.2f}")
    return "\n".join(lines)
