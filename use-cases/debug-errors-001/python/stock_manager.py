# stock_manager.py
def print_inventory_report(items):
    print("===== INVENTORY REPORT =====")
    # Iterate over the valid item indexes only.
    for i in range(len(items)):
        print(f"Item {i+1}: {items[i]['name']} - Quantity: {items[i]['quantity']}")
    print("============================")

def main():
    items = [
        {"name": "Laptop", "quantity": 15},
        {"name": "Mouse", "quantity": 30},
        {"name": "Keyboard", "quantity": 25}
    ]
    print_inventory_report(items)

if __name__ == "__main__":
    main()
