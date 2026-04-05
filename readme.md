# Restaurant Menu & Order Management System

A comprehensive Python command-line application that demonstrates advanced data structure manipulation through a practical restaurant order management system.

## Overview

This project (Part 2 of the assignment) focuses on working with Python's core data structures—**dictionaries**, **lists**, and **nested combinations**—to build a complete restaurant management system. Unlike Part 1 which emphasized basic operations, this part showcases complex data manipulation, nested structure traversal, and real-world data management patterns.

The system manages three key datasets:
1. **Menu** - Items with categories, prices, and availability
2. **Inventory** - Stock levels and reorder thresholds
3. **Sales Log** - Historical transaction data organized by date

## Features

### Task 1: Explore the Menu

**What it does:**
- Displays the complete menu organized by categories (Starters, Mains, Desserts)
- Generates comprehensive menu statistics
- Identifies pricing patterns and availability

**Key Concepts Demonstrated:**
- **Set Comprehension**: Extracts unique categories from nested dictionary
- **Dictionary Filtering**: Selects items matching specific criteria
- **Lambda Functions**: Used with `max()` to find most expensive item
- **Boolean Arithmetic**: Counts available items by summing boolean values
- **String Formatting**: Creates aligned, professional output with f-strings

**Operations Performed:**
1. Group and display all menu items by category
2. Count total items on the menu
3. Count available items
4. Identify the most expensive item
5. List all items priced under ₹150

**Example Output:**
```
===== Starters =====
Paneer Tikka       ₹180.00   [Available]
Chicken Wings      ₹220.00   [Unavailable]
Veg Soup           ₹120.00   [Available]

===== Mains =====
Butter Chicken     ₹320.00   [Available]
...

MENU STATISTICS:
Total number of items: 10
Available items: 8
Most expensive item: Butter Chicken (₹320.00)
```

---

### Task 2: Cart Operations

**What it does:**
- Simulates a customer building an order step-by-step
- Validates each item before adding to cart
- Handles edge cases gracefully (non-existent items, unavailable items)
- Prevents duplicate entries by updating quantities
- Generates detailed order summary with GST calculation

**Key Concepts Demonstrated:**
- **List of Dictionaries**: Cart structure `[{"item": "...", "quantity": N, "price": X}, ...]`
- **Validation Logic**: Multi-step checks before modifying data
- **Duplicate Prevention**: Updates existing entries instead of adding duplicates
- **List Searching**: Finds items in cart using loops
- **Tax Calculation**: Computes subtotal, GST (5%), and total
- **Helper Functions**: Encapsulates cart operations (add, remove, update)

**Cart Structure:**
```python
cart = [
    {"item": "Paneer Tikka", "quantity": 3, "price": 180.0},
    {"item": "Garlic Naan", "quantity": 2, "price": 40.0}
]
```

**Validation Sequence:**
1. ✓ Check if item exists in menu
2. ✓ Check if item is available
3. ✓ Check if item already in cart (update vs add new)

**Simulated Operations:**
1. Add "Paneer Tikka" × 2
2. Add "Gulab Jamun" × 1
3. Add "Paneer Tikka" × 1 (updates to quantity 3, doesn't duplicate)
4. Try "Mystery Burger" (rejected - doesn't exist)
5. Try "Chicken Wings" (rejected - unavailable)
6. Remove "Gulab Jamun"

**Final Order Summary:**
```
========== Order Summary ==========
Paneer Tikka       x3    ₹540.00
------------------------------------
Subtotal:                ₹540.00
GST (5%):                ₹27.00
Total Payable:           ₹567.00
====================================
```

---

### Task 3: Inventory Tracker with Deep Copy

**What it does:**
- Creates a protected backup of inventory data
- Processes order fulfillment by deducting stock
- Handles insufficient stock scenarios
- Generates reorder alerts for low-stock items
- Demonstrates the importance of deep copying nested structures

**Key Concepts Demonstrated:**
- **Deep Copy vs Shallow Copy**: `copy.deepcopy()` creates independent copy of nested dictionaries
- **Nested Dictionary Modification**: Updates stock values within nested structure
- **Stock Validation**: Prevents negative inventory
- **Threshold Comparison**: Identifies items needing reorder
- **Data Protection**: Preserves original data while allowing modifications

**Deep Copy Importance:**
```python
# Without deep copy (WRONG):
backup = inventory  # Both point to same object!
inventory["Item"]["stock"] = 0  # Also changes backup!

# With deep copy (CORRECT):
backup = copy.deepcopy(inventory)
inventory["Item"]["stock"] = 0  # Backup remains unchanged
```

**Inventory Structure:**
```python
inventory = {
    "Paneer Tikka": {
        "stock": 10,           # Current quantity
        "reorder_level": 3     # Alert threshold
    }
}
```

**Reorder Alert Logic:**
- If `stock ≤ reorder_level`, trigger warning
- Example: "⚠ Reorder Alert: Paneer Tikka — Only 7 unit(s) left (reorder level: 3)"

**Stock Deduction Handling:**
- **Sufficient stock**: Deduct full requested amount
- **Insufficient stock**: Deduct only available quantity, set to 0, show warning

---

### Task 4: Daily Sales Log Analysis

**What it does:**
- Analyzes multi-day sales data to extract business insights
- Calculates daily revenue totals
- Identifies peak sales days
- Tracks most popular menu items
- Dynamically adds new data and recalculates statistics
- Generates comprehensive order listings

**Key Concepts Demonstrated:**
- **Nested Structure Traversal**: Navigating `dict → list → dict` hierarchy
- **Aggregate Calculations**: Summing revenues across nested structures
- **Frequency Counting**: Tracking item occurrences using dictionaries
- **Dynamic Data Addition**: Modifying sales_log at runtime
- **enumerate()**: Automatic numbering for list items
- **Data Sorting**: Organizing output chronologically

**Sales Log Structure:**
```python
sales_log = {
    "2025-01-01": [                    # Date key
        {                              # Order dictionary
            "order_id": 1,
            "items": ["Item1", "Item2"],  # List of items
            "total": 220.0
        }
    ]
}
```

**Analysis Performed:**
1. **Daily Revenue**: Sum all order totals per date
2. **Best-Selling Day**: Find date with highest revenue using `max()`
3. **Most Ordered Item**: Count item appearances across all orders
4. **Dynamic Updates**: Add new day (2025-01-05) and recalculate
5. **Complete Order List**: Numbered list using `enumerate()`

**Example Output:**
```
--- Revenue Per Day ---
2025-01-01: ₹790.00
2025-01-02: ₹560.00
2025-01-03: ₹960.00
2025-01-04: ₹570.00
2025-01-05: ₹750.00

--- Best-Selling Day ---
Date: 2025-01-03 with total revenue of ₹960.00

--- Most Ordered Item ---
Most ordered item: Garlic Naan
Appeared in 8 orders across all days

--- All Orders (Numbered List) ---
 1.  [2025-01-01] Order #1   — ₹220.00  — Items: Paneer Tikka, Garlic Naan
 2.  [2025-01-01] Order #2   — ₹210.00  — Items: Gulab Jamun, Veg Soup
...
```

---

## How to Run

### Prerequisites
- Python 3.x or higher installed on your system

### Execution Steps

1. **Download the script** to your local machine

2. **Open a terminal/command prompt** and navigate to the directory:
   ```bash
   cd path/to/your/directory
   ```

3. **Run the program**:
   ```bash
   python part2_order_system.py
   ```

4. **View the output**:
   - All four tasks execute automatically in sequence
   - Results are displayed in the terminal with clear section headers
   - No user input required (fully automated demonstration)