import sys
inventory = {}
if len(sys.argv) == 1:
    print("Usage: python3 ft_inventory_system.py item:quantity ...")
    exit(1)
print("=== Inventory System Analysis ===")
for i in sys.argv[1:]:
    if ":" not in i:
        print(f"Error - invalid parameter '{i}'")
        continue
    try:
        item, quantity = i.split(":")
        item = item.strip()
        quantity = quantity.strip()
    except ValueError:
        print(f"Error - invalid parameter '{i}'")
        continue
    try:
        quantity_int = int(quantity)
    except ValueError as e:
        print(f"Quantity error for '{item}': {e}")
        continue
    if quantity_int <= 0:
        print(f"Quantity error for '{item}': quantity must be greater than 0")
        continue
    if item in inventory:
        print(f"Redundant item '{item}' - discarding")
        continue
    inventory[item] = quantity_int
print(f"Got inventory: {inventory}")
lsts = list(inventory.keys())
print(f"Item list: {lsts}")
tnk = list(inventory.values())
sum_vals = sum(tnk)
print(f"Total quantity of the {len(inventory)} items: {sum_vals}")
if inventory:
    for i, x in inventory.items():
        print(
            f"Item {i} represents "
            f"{round(((x / sum_vals) * 100), 1)}%"
        )
    most_list = list(inventory.keys())
    most_item = most_list[0]
    maximum_quantity = inventory[most_item]
    for i, j in inventory.items():
        if j > maximum_quantity:
            maximum_quantity = j
            most_item = i
    print(
        f"Item most abundant: "
        f"{most_item} with quantity {maximum_quantity}"
    )
    least_list = list(inventory.keys())
    least_item = least_list[0]
    minimum_quantity = inventory[least_item]
    for i, j in inventory.items():
        if j < minimum_quantity:
            minimum_quantity = j
            least_item = i
    print(
        f"Item least abundant: "
        f"{least_item} with quantity {minimum_quantity}"
    )
inventory["magic_item"] = 1
print(f"Updated inventory: {inventory}")
