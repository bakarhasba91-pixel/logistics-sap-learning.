# inventory_calculator.py
# A simple utility to calculate the total value of stock items.

def calculate_inventory_value(item_name, quantity, unit_price):
    """
    Calculates the total monetary value of an inventory item.
    Formula: Total Value = Quantity * Unit Price
    """
    total_value = quantity * unit_price
    print(f"Item: {item_name}")
    print(f"Quantity: {quantity}")
    print(f"Unit Price: €{unit_price:.2f}")
    print(f"Total Stock Value: €{total_value:.2f}")
    return total_value

# Example calculation for a warehouse item
calculate_inventory_value("Logistics Scanner Model X", 120, 45.00)
