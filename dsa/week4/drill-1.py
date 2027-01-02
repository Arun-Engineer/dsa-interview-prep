# shape01_basket.py

def can_assign_delivery(new_order_items: dict, current_rider_load: int, max_capacity: int) -> bool:

    """
    Calculate the total weight of items in a basket and check if it exceeds a threshold.

    Args:
        new_order_items (dict): A dictionary where keys are item names and values are their weights in grams.
        current_rider_load (int): The current load of the rider in grams.
        max_capacity (int): The maximum capacity of the rider in grams.

    Returns:
        bool: True if the total weight is less than or equal to the threshold, False otherwise.
    """
    

    if current_rider_load < 0 or max_capacity <= 0:
        raise ValueError("Current rider load must be non-negative and maximum capacity must be positive.")

    if new_order_items is None:
        raise ValueError("new_order_items cannot be None.")

    if not new_order_items:
        return False
    
    for item in new_order_items.values():

        if item["name"] is None or item["name"] == "":
            raise ValueError("Item name cannot be None or empty.")

        if item["qty"] <=0 or item["weight"] <= 0:
            raise ValueError("Item quantity and weight must be positive values.")

    total_weight = sum(item["qty"] * item["weight"] for item in new_order_items.values())

    combined_weight = current_rider_load + total_weight

    if combined_weight > max_capacity:
        return False

    return True



valid_items = {
    "item_01": {"name": "Rice", "qty": 2, "weight": 1000.0},
    "item_02": {"name": "Sugar", "qty": 3, "weight": 1000.0}
}

empty_items = {}

missing_name = {
    "item_01": {"qty": 2, "weight": 1000.0}
}

empty_name = {
    "item_01": {"name": "", "qty": 2, "weight": 1000.0}
}

missing_qty = {
    "item_01": {"name": "Rice", "weight": 1000.0}
}

zero_qty = {
    "item_01": {"name": "Rice", "qty": 0, "weight": 1000.0}
}

negative_qty = {
    "item_01": {"name": "Rice", "qty": -1, "weight": 1000.0}
}

missing_weight = {
    "item_01": {"name": "Rice", "qty": 2}
}

zero_weight = {
    "item_01": {"name": "Rice", "qty": 2, "weight": 0.0}
}

negative_weight = {
    "item_01": {"name": "Rice", "qty": 2, "weight": -1.0}
}

invalid_qty_type = {
    "item_01": {"name": "Rice", "qty": "2", "weight": 1000.0}
}

invalid_weight_type = {
    "item_01": {"name": "Rice", "qty": 2, "weight": "1000"}
}

decimal_weight = {
    "item_01": {"name": "Rice", "qty": 2, "weight": 1250.5}
}

# Valid delivery assignment
assert can_assign_delivery(valid_items, 0, 10000) == True, "Expected True for valid delivery assignment."

# Rider already carrying another order
assert can_assign_delivery(valid_items, 2000, 10000) == True, "Expected True when combined weight is within capacity."

# Exceeding maximum capacity
assert can_assign_delivery(valid_items, 6000, 10000) == False, "Expected False for exceeding capacity."

# Empty customer order
assert can_assign_delivery(empty_items, 0, 10000) == False, "Expected False for empty customer order."

# Empty customer order with existing rider load
assert can_assign_delivery(empty_items, 5000, 10000) == False, "Expected False for assigning an empty order."

# Valid decimal weight
assert can_assign_delivery(decimal_weight, 0, 10000) == True, "Expected True for valid decimal weight."

# Combined weight = 9999 grams
assert can_assign_delivery(valid_items, 4999, 10000) == True, "Expected True for weight below maximum capacity."

# Combined weight = 10000 grams
assert can_assign_delivery(valid_items, 5000, 10000) == True, "Expected True for weight equal to maximum capacity."

# Combined weight = 10001 grams
assert can_assign_delivery(valid_items, 5001, 10000) == False, "Expected False for weight above maximum capacity."

# Rider already at maximum capacity
assert can_assign_delivery(valid_items, 10000, 10000) == False, "Expected False when rider is already at maximum capacity."

# Rider already exceeding maximum capacity
assert can_assign_delivery(valid_items, 10001, 10000) == False, "Expected False when rider exceeds maximum capacity."

# Capacity below order weight
assert can_assign_delivery(valid_items, 0, 4999) == False, "Expected False when capacity is below order weight."

# Capacity equal to order weight
assert can_assign_delivery(valid_items, 0, 5000) == True, "Expected True when capacity equals order weight."

# Capacity above order weight
assert can_assign_delivery(valid_items, 0, 5001) == True, "Expected True when capacity exceeds order weight."

print("All test cases passed!")