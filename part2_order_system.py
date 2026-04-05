"""
Restaurant Menu & Order Management System
A comprehensive order management system using Python's core data structures and libraries.
"""

import copy

# PROVIDED DATA

menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}


# TASK 1 - EXPLORE THE MENU

def task_1_explore_menu():
    """
    Display the menu grouped by category and compute menu statistics.
    
    Demonstrates:
    - Nested dictionary traversal
    - Set comprehension to extract unique values
    - Dictionary filtering
    - Finding max values
    - Formatted string output
    """
    print("\n" + "="*60)
    print("TASK 1 - EXPLORE THE MENU")
    print("="*60)
    
    # PART 1: Print menu grouped by category
    # Strategy: First extract unique categories, then filter items by each category
    
    # Extract unique categories using set comprehension
    # This loops through all menu items and collects their category values
    categories = {details["category"] for details in menu.values()}
    
    # Loop through each category and print items belonging to it
    for category in sorted(categories):  # sorted() for consistent ordering
        print(f"\n===== {category} =====")
        
        # Loop through all menu items
        for item_name, details in menu.items():
            # Filter: only print items that belong to current category
            if details["category"] == category:
                # Determine status text based on availability boolean
                status = "Available" if details["available"] else "Unavailable"
                
                # Format output with alignment:
                # <18 = left-align in 18-character width
                # .2f = format float with 2 decimal places
                print(f"{item_name:<18} ₹{details['price']:<7.2f} [{status}]")
    
    print("\n" + "-"*60)
    
    # PART 2: Compute menu statistics using dictionary methods
    
    # Count total items using len() on the dictionary
    total_items = len(menu)
    
    # Count available items by summing boolean values
    # In Python, True=1 and False=0, so sum() counts True values
    available_count = sum(1 for details in menu.values() if details["available"])
    
    # Find most expensive item using max() with key parameter
    # key=lambda tells max() what to compare (in this case, the price)
    most_expensive_name = max(menu, key=lambda name: menu[name]["price"])
    most_expensive_price = menu[most_expensive_name]["price"]
    
    # Print statistics
    print("MENU STATISTICS:")
    print(f"Total number of items on the menu: {total_items}")
    print(f"Total number of available items:   {available_count}")
    print(f"Most expensive item:                {most_expensive_name} (₹{most_expensive_price:.2f})")
    
    # Find all items priced under ₹150
    print("\nAll items priced under ₹150:")
    for item_name, details in menu.items():
        if details["price"] < 150:
            print(f"  - {item_name}: ₹{details['price']:.2f}")


# TASK 2 - CART OPERATIONS

def task_2_cart_operations():
    """
    Simulate customer order placement with cart management.
    
    Demonstrates:
    - List of dictionaries manipulation
    - Item validation (existence, availability)
    - Duplicate prevention (update quantity instead of adding new entry)
    - List searching and modification
    - Subtotal, tax, and total calculations
    """
    print("\n" + "="*60)
    print("TASK 2 - CART OPERATIONS")
    print("="*60)
    
    # Initialize empty cart as a list of dictionaries
    # Each dictionary will have: {"item": name, "quantity": count, "price": unit_price}
    cart = []
    
    # Add item to cart
    def add_to_cart(item_name, quantity):
        """
        Add an item to the cart with validation.
        
        Validation checks:
        1. Does item exist in menu?
        2. Is item marked as available?
        3. Is item already in cart? (if yes, update quantity instead)
        """
        print(f"\nAttempting to add: {item_name} x{quantity}")
        
        # CHECK 1: Does item exist in menu dictionary?
        if item_name not in menu:
            print(f"Cannot add '{item_name}' - item does not exist in menu")
            return
        
        # CHECK 2: Is item available?
        if not menu[item_name]["available"]:
            print(f"Cannot add '{item_name}' - item is unavailable")
            return
        
        # CHECK 3: Is item already in cart?
        # Loop through cart to check for existing entry
        for cart_item in cart:
            if cart_item["item"] == item_name:
                # Item found - update quantity instead of adding new entry
                cart_item["quantity"] += quantity
                print(f"  ✓ Updated '{item_name}' quantity to {cart_item['quantity']}")
                return
        
        # Item not in cart - add new entry
        # Get price from menu dictionary
        item_price = menu[item_name]["price"]
        cart.append({
            "item": item_name,
            "quantity": quantity,
            "price": item_price
        })
        print(f"  ✓ Added '{item_name}' x{quantity} to cart")
    
    # HELPER FUNCTION: Remove item from cart
    def remove_from_cart(item_name):
        """Remove an item from the cart by name."""
        print(f"\nAttempting to remove: {item_name}")
        
        # Loop through cart with index to enable removal
        for i, cart_item in enumerate(cart):
            if cart_item["item"] == item_name:
                # Found the item - remove it using pop()
                cart.pop(i)
                print(f"  ✓ Removed '{item_name}' from cart")
                return
        
        # Item not found in cart
        print(f"Cannot remove '{item_name}' - item not in cart")
    
    # HELPER FUNCTION: Update quantity
    def update_quantity(item_name, new_quantity):
        """Update the quantity of an existing cart item."""
        print(f"\nAttempting to update: {item_name} to quantity {new_quantity}")
        
        for cart_item in cart:
            if cart_item["item"] == item_name:
                cart_item["quantity"] = new_quantity
                print(f"  ✓ Updated '{item_name}' quantity to {new_quantity}")
                return
        
        print(f"Cannot update '{item_name}' - item not in cart")
    
    # Print current cart
    def print_cart():
        """Display current cart contents."""
        print("\n--- Current Cart ---")
        if not cart:
            print("(Cart is empty)")
        else:
            for cart_item in cart:
                # Calculate line total: price × quantity
                line_total = cart_item["price"] * cart_item["quantity"]
                print(f"  {cart_item['item']:<18} x{cart_item['quantity']:<3} ₹{line_total:.2f}")
        print("-" * 40)
    
    # SIMULATE ORDER SEQUENCE
    
    # Step 1: Add Paneer Tikka × 2
    add_to_cart("Paneer Tikka", 2)
    print_cart()
    
    # Step 2: Add Gulab Jamun × 1
    add_to_cart("Gulab Jamun", 1)
    print_cart()
    
    # Step 3: Add Paneer Tikka × 1 (should update to 3, not create duplicate)
    add_to_cart("Paneer Tikka", 1)
    print_cart()
    
    # Step 4: Try to add non-existent item
    add_to_cart("Mystery Burger", 1)
    print_cart()
    
    # Step 5: Try to add unavailable item
    add_to_cart("Chicken Wings", 2)
    print_cart()
    
    # Step 6: Remove Gulab Jamun
    remove_from_cart("Gulab Jamun")
    print_cart()
    
    # PRINT FINAL ORDER SUMMARY
    print("\n" + "="*40)
    print("========== Order Summary ==========")
    
    # Calculate subtotal by summing all line totals
    subtotal = 0
    for cart_item in cart:
        line_total = cart_item["price"] * cart_item["quantity"]
        subtotal += line_total
        # Print each item with formatted output
        print(f"{cart_item['item']:<18} x{cart_item['quantity']:<3} ₹{line_total:.2f}")
    
    # Calculate GST (5% of subtotal)
    gst = subtotal * 0.05
    
    # Calculate final total
    total_payable = subtotal + gst
    
    print("-" * 36)
    print(f"Subtotal:                ₹{subtotal:.2f}")
    print(f"GST (5%):                ₹{gst:.2f}")
    print(f"Total Payable:           ₹{total_payable:.2f}")
    print("=" * 36)
    
    # Return cart for use in Task 3
    return cart

# TASK 3 - INVENTORY TRACKER WITH DEEP COPY

def task_3_inventory_tracker(cart):
    """
    Manage inventory with deep copy protection and order fulfillment.
    
    Demonstrates:
    - Deep copy vs shallow copy
    - Nested dictionary modification
    - Stock deduction with validation
    - Threshold-based alerts
    """
    print("\n" + "="*60)
    print("TASK 3 - INVENTORY TRACKER WITH DEEP COPY")
    print("="*60)
    
    # STEP 1: Create deep copy of inventory
    # Deep copy creates a completely independent copy of nested structures
    # Changes to 'inventory' will NOT affect 'inventory_backup'
    inventory_backup = copy.deepcopy(inventory)
    print("\n✓ Created deep copy of inventory as 'inventory_backup'")
    
    # STEP 2: Demonstrate deep copy works by modifying original
    print("\n--- Demonstrating Deep Copy Protection ---")
    print(f"BEFORE modification - Paneer Tikka stock in inventory: {inventory['Paneer Tikka']['stock']}")
    print(f"BEFORE modification - Paneer Tikka stock in backup:    {inventory_backup['Paneer Tikka']['stock']}")
    
    # Modify the original inventory
    original_stock = inventory["Paneer Tikka"]["stock"]
    inventory["Paneer Tikka"]["stock"] = 999
    
    print(f"\nAFTER modification - Paneer Tikka stock in inventory:  {inventory['Paneer Tikka']['stock']}")
    print(f"AFTER modification - Paneer Tikka stock in backup:     {inventory_backup['Paneer Tikka']['stock']}")
    print("Backup remains unchanged - deep copy is working!")
    
    # STEP 3: Restore inventory to original state
    inventory["Paneer Tikka"]["stock"] = original_stock
    print(f"\n✓ Restored Paneer Tikka stock to {original_stock}")
    
    # STEP 4: Simulate order fulfillment - deduct cart quantities from inventory
    print("\n--- Processing Order Fulfillment ---")
    
    for cart_item in cart:
        item_name = cart_item["item"]
        requested_qty = cart_item["quantity"]
        
        # Check if item exists in inventory (it should, but good to verify)
        if item_name in inventory:
            current_stock = inventory[item_name]["stock"]
            
            # Check if we have enough stock
            if current_stock >= requested_qty:
                # Sufficient stock - deduct full amount
                inventory[item_name]["stock"] -= requested_qty
                print(f"✓ Deducted {requested_qty} units of {item_name} (Remaining: {inventory[item_name]['stock']})")
            else:
                # Insufficient stock - deduct only what's available
                print(f"⚠ Warning: Requested {requested_qty} units of {item_name}, but only {current_stock} available")
                print(f"  Deducting {current_stock} units (all available stock)")
                inventory[item_name]["stock"] = 0
    
    # STEP 5: Check for items needing reorder
    print("\n--- Reorder Alerts ---")
    
    # Loop through all inventory items
    for item_name, details in inventory.items():
        current_stock = details["stock"]
        reorder_level = details["reorder_level"]
        
        # Check if stock is at or below reorder threshold
        if current_stock <= reorder_level:
            print(f"⚠ Reorder Alert: {item_name} — Only {current_stock} unit(s) left (reorder level: {reorder_level})")
    
    # STEP 6: Print both inventories to show they differ
    print("\n--- Comparing Inventory vs Backup ---")
    print("\nCurrent Inventory (after order fulfillment):")
    for item_name, details in inventory.items():
        print(f"  {item_name:<18} Stock: {details['stock']}")
    
    print("\nInventory Backup (unchanged):")
    for item_name, details in inventory_backup.items():
        print(f"  {item_name:<18} Stock: {details['stock']}")
    
    print("\n✓ Backup successfully protected original data!")


# TASK 4 - DAILY SALES LOG ANALYSIS

def task_4_sales_analysis():
    """
    Analyze sales data across multiple days.
    
    Demonstrates:
    - Nested dictionary and list traversal
    - Revenue aggregation
    - Finding maximum values
    - Item frequency counting
    - Dynamic data addition
    - enumerate() for numbering
    """
    print("\n" + "="*60)
    print("TASK 4 - DAILY SALES LOG ANALYSIS")
    print("="*60)
    
    # PART 1: Print total revenue per day
    print("\n--- Revenue Per Day ---")
    
    # Dictionary to store daily totals for later use
    daily_totals = {}
    
    # Loop through each date and its orders
    for date, orders in sales_log.items():
        # Sum all order totals for this date
        # Each order is a dict with a "total" key
        day_revenue = sum(order["total"] for order in orders)
        daily_totals[date] = day_revenue
        print(f"{date}: ₹{day_revenue:.2f}")
    
    # PART 2: Find best-selling day (highest revenue)
    # max() with key parameter finds the date with maximum revenue
    best_day = max(daily_totals, key=daily_totals.get)
    best_revenue = daily_totals[best_day]
    
    print(f"\n--- Best-Selling Day ---")
    print(f"Date: {best_day} with total revenue of ₹{best_revenue:.2f}")
    
    # PART 3: Find most ordered item
    # Count how many times each item appears across all orders
    print("\n--- Most Ordered Item ---")
    
    # Dictionary to count item occurrences
    item_order_count = {}
    
    # Loop through all dates
    for date, orders in sales_log.items():
        # Loop through all orders on that date
        for order in orders:
            # Loop through all items in that order
            for item in order["items"]:
                # Increment count for this item
                # .get(item, 0) returns 0 if item not yet in dictionary
                item_order_count[item] = item_order_count.get(item, 0) + 1
    
    # Find item with highest count
    most_ordered = max(item_order_count, key=item_order_count.get)
    order_count = item_order_count[most_ordered]
    
    print(f"Most ordered item: {most_ordered}")
    print(f"Appeared in {order_count} orders across all days")
    
    # PART 4: Add new day to sales log
    print("\n--- Adding New Day: 2025-01-05 ---")
    
    # Add new date with its orders to the sales_log dictionary
    sales_log["2025-01-05"] = [
        {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
        {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"],                     "total": 260.0},
    ]
    
    print("✓ Added 2 new orders for 2025-01-05")
    
    # Reprint revenue per day to show updated stats
    print("\n--- Updated Revenue Per Day ---")
    daily_totals = {}  # Recalculate
    
    for date, orders in sales_log.items():
        day_revenue = sum(order["total"] for order in orders)
        daily_totals[date] = day_revenue
        print(f"{date}: ₹{day_revenue:.2f}")
    
    # Recalculate best-selling day
    best_day = max(daily_totals, key=daily_totals.get)
    best_revenue = daily_totals[best_day]
    
    print(f"\n--- Updated Best-Selling Day ---")
    print(f"Date: {best_day} with total revenue of ₹{best_revenue:.2f}")
    
    # PART 5: Print numbered list of all orders using enumerate()
    print("\n--- All Orders (Numbered List) ---")
    
    # Create a flat list of all orders with their dates
    all_orders = []
    
    # Loop through dates in sorted order for consistent output
    for date in sorted(sales_log.keys()):
        orders = sales_log[date]
        for order in orders:
            # Store tuple of (date, order_data)
            all_orders.append((date, order))
    
    # enumerate() provides automatic numbering starting from 1
    for index, (date, order) in enumerate(all_orders, start=1):
        order_id = order["order_id"]
        total = order["total"]
        # Join items with commas
        items_str = ", ".join(order["items"])
        
        # Print formatted order line
        print(f"{index:2}.  [{date}] Order #{order_id:<3} — ₹{total:<7.2f} — Items: {items_str}")


# MAIN EXECUTION

def main():
    """
    Main function to execute all tasks in sequence.
    """
    print("\n" + "="*60)
    print("RESTAURANT MENU & ORDER MANAGEMENT SYSTEM")
    print("="*60)
    
    # Execute Task 1: Explore the Menu
    task_1_explore_menu()
    
    # Execute Task 2: Cart Operations (returns cart for Task 3)
    cart = task_2_cart_operations()
    
    # Execute Task 3: Inventory Tracker with Deep Copy
    task_3_inventory_tracker(cart)
    
    # Execute Task 4: Sales Log Analysis
    task_4_sales_analysis()
    
    print("\n" + "="*60)
    print("ALL TASKS COMPLETED SUCCESSFULLY!")
    print("="*60 + "\n")


# Entry point - only runs when script is executed directly
if __name__ == "__main__":
    main()
