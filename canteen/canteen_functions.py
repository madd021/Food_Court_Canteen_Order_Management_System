"""
Canteen operations and business logic module.
Handles Food Menu Management and Customer Order Management.
"""

from data.sample_data import menu_items, initial_orders


# ==========================================================
# 1. FOOD MENU MANAGEMENT
# ==========================================================

def display_menu(items=None):
    """
    Display food menu items in a clean tabular format.
    :param items: List of food item dictionaries (defaults to master menu_items).
    """
    if items is None:
        items = menu_items

    if not items:
        print("No food items available in the menu.")
        return

    print("\n" + "=" * 75)
    print(f"{'ID':<6}{'Item Name':<30}{'Category':<15}{'Price (Rs.)':<12}{'Prep Station'}")
    print("=" * 75)
    for food in items:
        fid = food.get("food_id", food.get("id", "N/A"))
        name = food.get("name", "Unknown")
        cat = food.get("category", "General")
        price = food.get("price", 0.0)
        station = food.get("station", "Main Kitchen")
        print(f"{fid:<6}{name:<30}{cat:<15}{price:<12.2f}{station}")
    print("=" * 75)


def find_food_by_id(food_id, items=None):
    """
    Find a food item from the menu by its unique ID.
    :param food_id: Integer food ID.
    :param items: List of food items to search.
    :return: Food dictionary if found, else None.
    """
    if items is None:
        items = menu_items

    for food in items:
        fid = food.get("food_id", food.get("id"))
        if fid == food_id:
            return food
    return None


def add_food_item(name, category, price, station="Main Kitchen", items=None):
    """
    Add a new food item to the menu with validation and auto-generated ID.
    :param name: String item name.
    :param category: String category.
    :param price: Float item price.
    :param station: String station name.
    :param items: List to append into (defaults to master menu_items).
    :return: The newly created food item dictionary, or None if invalid.
    """
    if items is None:
        items = menu_items

    if not name or not name.strip():
        print("Error: Food item name cannot be empty.")
        return None

    try:
        price = float(price)
        if price <= 0:
            print("Error: Food price must be greater than zero.")
            return None
    except (ValueError, TypeError):
        print("Error: Invalid price entered.")
        return None

    # Auto-generate next Food ID (max + 1, default 101)
    new_id = max(
        (food.get("food_id", food.get("id", 100)) for food in items),
        default=100
    ) + 1

    new_item = {
        "food_id": new_id,
        "name": name.strip(),
        "category": category.strip() if category else "General",
        "price": round(price, 2),
        "station": station.strip() if station else "Main Kitchen"
    }

    items.append(new_item)
    print(f"Success: Food item '{new_item['name']}' added with ID {new_id} (Price: Rs. {new_item['price']:.2f}).")
    return new_item


def update_food_item(food_id, name=None, category=None, price=None, station=None, items=None):
    """
    Update details of an existing food item.
    :param food_id: ID of food item to update.
    :param name: Updated name (optional).
    :param category: Updated category (optional).
    :param price: Updated price (optional).
    :param station: Updated station (optional).
    :param items: List of food items.
    :return: Updated food item dict if successful, else None.
    """
    if items is None:
        items = menu_items

    food = find_food_by_id(food_id, items)
    if not food:
        print(f"Error: Food item with ID {food_id} not found.")
        return None

    if name is not None and name.strip():
        food["name"] = name.strip()

    if category is not None and category.strip():
        food["category"] = category.strip()

    if price is not None:
        try:
            val = float(price)
            if val > 0:
                food["price"] = round(val, 2)
            else:
                print("Warning: Price must be positive. Price not modified.")
        except (ValueError, TypeError):
            print("Warning: Invalid price format. Price not modified.")

    if station is not None and station.strip():
        food["station"] = station.strip()

    print(f"Success: Food item #{food_id} successfully updated.")
    return food


def delete_food_item(food_id, items=None):
    """
    Delete a food item from the menu by ID.
    :param food_id: Integer food ID.
    :param items: List of food items.
    :return: True if deleted, False otherwise.
    """
    if items is None:
        items = menu_items

    food = find_food_by_id(food_id, items)
    if food:
        items.remove(food)
        print(f"Success: Food item #{food_id} ('{food['name']}') removed from menu.")
        return True
    else:
        print(f"Error: Food item with ID {food_id} not found.")
        return False


# ==========================================================
# 2. CUSTOMER ORDER MANAGEMENT
# ==========================================================

def create_order(customer_name, phone, items_ordered, priority=3, orders_list=None):
    """
    Validate customer details, calculate total bill, generate order ID, and create order record.
    :param customer_name: String customer name.
    :param phone: String phone number or contact token.
    :param items_ordered: List of dicts: [{"food_id": int, "name": str, "quantity": int, "price": float}]
    :param priority: Integer (1=VIP, 2=Express, 3=Normal).
    :param orders_list: Target orders list (defaults to initial_orders).
    :return: Created order dictionary, or None if validation fails.
    """
    if orders_list is None:
        orders_list = initial_orders

    if not customer_name or not customer_name.strip():
        print("Error: Customer name cannot be empty.")
        return None

    if not items_ordered or len(items_ordered) == 0:
        print("Error: An order must contain at least one food item.")
        return None

    # Calculate item subtotals and grand total
    calculated_items = []
    total_amount = 0.0

    for itm in items_ordered:
        qty = int(itm.get("quantity", 1))
        if qty <= 0:
            continue
        price = float(itm.get("price", 0.0))
        subtotal = round(qty * price, 2)
        total_amount += subtotal

        calculated_items.append({
            "food_id": itm.get("food_id"),
            "name": itm.get("name"),
            "quantity": qty,
            "price": price,
            "subtotal": subtotal
        })

    if not calculated_items:
        print("Error: No valid items with positive quantity.")
        return None

    # Auto-generate next Order ID (max + 1, starting from 501)
    new_order_id = max(
        (o.get("order_id", o.get("id", 500)) for o in orders_list),
        default=500
    ) + 1

    # Form formatted time
    import datetime
    current_time = datetime.datetime.now().strftime("%I:%M %p")

    new_order = {
        "order_id": new_order_id,
        "customer_name": customer_name.strip(),
        "phone": str(phone).strip() if phone else "N/A",
        "items": calculated_items,
        "total_amount": round(total_amount, 2),
        "status": "Pending",
        "priority": int(priority) if priority in (1, 2, 3) else 3,
        "order_time": current_time
    }

    orders_list.append(new_order)
    print(f"Order #{new_order_id} created successfully for {customer_name}. Total: Rs. {new_order['total_amount']:.2f}")
    return new_order


def display_order_details(order):
    """
    Display comprehensive formatted bill receipt for an order.
    :param order: Order dictionary.
    """
    if not order:
        print("No order details to display.")
        return

    priority_map = {1: "VIP / Urgent", 2: "Express", 3: "Normal"}
    pri_label = priority_map.get(order.get("priority", 3), "Standard")

    print("\n" + "=" * 55)
    print("           FOOD COURT ORDER RECEIPT")
    print("=" * 55)
    print(f" Order ID    : #{order.get('order_id')}")
    print(f" Customer    : {order.get('customer_name')}")
    print(f" Phone/Token : {order.get('phone', 'N/A')}")
    print(f" Order Time  : {order.get('order_time', 'N/A')}")
    print(f" Order Type  : {pri_label}")
    print(f" Status      : {order.get('status', 'Pending')}")
    print("-" * 55)
    print(f"{'Item Name':<28}{'Qty':<6}{'Price':<10}{'Subtotal'}")
    print("-" * 55)
    for itm in order.get("items", []):
        print(f"{itm['name']:<28}{itm['quantity']:<6}{itm['price']:<10.2f}Rs. {itm['subtotal']:.2f}")
    print("-" * 55)
    print(f"{'Total Bill Amount:':<44}Rs. {order.get('total_amount', 0.0):.2f}")
    print("=" * 55 + "\n")


def display_all_orders(orders_list=None):
    """
    Display a summary list of all orders.
    :param orders_list: List of order dictionaries.
    """
    if orders_list is None:
        orders_list = initial_orders

    if not orders_list:
        print("No customer orders recorded.")
        return

    print("\n" + "=" * 80)
    print(f"{'Order ID':<10}{'Customer Name':<22}{'Phone':<14}{'Amount':<12}{'Status':<14}{'Priority'}")
    print("=" * 80)
    priority_names = {1: "1-VIP", 2: "2-Express", 3: "3-Normal"}
    for o in orders_list:
        oid = o.get("order_id", o.get("id", "N/A"))
        cust = o.get("customer_name", "Guest")
        phone = o.get("phone", "N/A")
        amt = f"Rs. {o.get('total_amount', 0.0):.2f}"
        status = o.get("status", "Pending")
        pri = priority_names.get(o.get("priority", 3), str(o.get("priority", 3)))
        print(f"{oid:<10}{cust:<22}{phone:<14}{amt:<12}{status:<14}{pri}")
    print("=" * 80)
