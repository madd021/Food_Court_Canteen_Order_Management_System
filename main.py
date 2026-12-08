"""
Food Court / Canteen Order Management System
Student Name: PATEL MADHAV VAIBHAVKUMAR
Roll Number: ADT26COMM0727
Subject: Data Structure Using Python (26MCAC102)

Main Command-Line Interface (CLI).
Integrates Custom Data Structures:
- Singly Linked List (Active Orders)
- FIFO Queue (Kitchen Preparation Queue)
- Priority Queue (VIP / Express Orders)
- Stack (Undo Last Order Action)
- Binary Search Tree (Fast Order ID Lookup)
- Graph (Food Counter & Station Network Traversal with BFS/DFS)
"""

import sys
from data.sample_data import menu_items, initial_orders
from canteen.canteen_functions import (
    display_menu,
    find_food_by_id,
    add_food_item,
    update_food_item,
    delete_food_item,
    create_order,
    display_order_details,
    display_all_orders
)
from canteen.search_sort import (
    linear_search_food_by_id,
    linear_search_food_by_name,
    linear_search_order_by_id,
    bubble_sort_food_by_price,
    insertion_sort_orders_by_amount
)
from structure.linked_list import OrderLinkedList
from structure.queue import OrderQueue
from structure.priority_queue import OrderPriorityQueue
from structure.stack import OrderStack
from structure.binary_search_tree import BinarySearchTree
from structure.graph import CanteenGraph


def setup_canteen_graph():
    """Build and return the network of food counters and preparation stations."""
    g = CanteenGraph()
    # Add bidirectional connections
    g.add_connection("Billing Desk", "Beverage Counter")
    g.add_connection("Billing Desk", "Snack Counter")
    g.add_connection("Billing Desk", "Burger Station")
    g.add_connection("Burger Station", "Pizza Station")
    g.add_connection("Snack Counter", "Dosa Counter")
    g.add_connection("Pizza Station", "Chinese Wok")
    g.add_connection("Dosa Counter", "Meals Counter")
    g.add_connection("Chinese Wok", "Pickup & Delivery Counter")
    g.add_connection("Meals Counter", "Pickup & Delivery Counter")
    return g


def display_main_menu():
    """Print the interactive main menu."""
    print("\n" + "=" * 60)
    print("   FOOD COURT / CANTEEN ORDER MANAGEMENT SYSTEM")
    print("   Student: PATEL MADHAV VAIBHAVKUMAR (ADT26COMM0727)")
    print("=" * 60)
    print(" 1.  Display Food Menu")
    print(" 2.  Add New Food Item to Menu")
    print(" 3.  Update Existing Food Item")
    print(" 4.  Delete Food Item from Menu")
    print(" 5.  Search Food Item (Linear Search)")
    print(" 6.  Sort Food Items by Price (Bubble Sort)")
    print(" 7.  Place New Customer Order")
    print(" 8.  Display Active Orders (Linked List)")
    print(" 9.  Process Next Order in Kitchen (FIFO Queue)")
    print(" 10. Manage Priority Queue (VIP / Express Orders)")
    print(" 11. Undo Last Order Action (Stack LIFO)")
    print(" 12. Search Order by ID using Binary Search Tree (BST)")
    print(" 13. Sort Orders by Total Bill Amount (Insertion Sort)")
    print(" 14. Food Counter Network Routing (Graph BFS & DFS)")
    print(" 15. View Sales & Summary Report")
    print(" 16. Exit Application")
    print("=" * 60)


def main():
    # Initialize Data Structures
    order_list = OrderLinkedList()
    order_queue = OrderQueue()
    priority_queue = OrderPriorityQueue()
    action_stack = OrderStack()
    order_tree = BinarySearchTree()
    canteen_graph = setup_canteen_graph()

    # Populate initial orders into data structures
    for order in initial_orders:
        order_list.add_order(order)
        order_tree.insert(order["order_id"], order)
        if order.get("status") in ("Pending", "Preparing"):
            order_queue.enqueue(order)
            priority_queue.enqueue(order, order.get("priority", 3))

    print("\nFood Court Order Management System initialized with sample records.")

    while True:
        display_main_menu()
        choice = input("Enter your choice (1-16): ").strip()

        # 1. Display Food Menu
        if choice == "1":
            print("\n--- MASTER FOOD MENU ---")
            display_menu(menu_items)

        # 2. Add New Food Item
        elif choice == "2":
            print("\n--- ADD NEW FOOD ITEM ---")
            name = input("Enter food item name: ").strip()
            if not name:
                print("Error: Food name cannot be empty.")
                continue
            cat = input("Enter category (Fast Food, Beverages, South Indian, Meals, etc.): ").strip()
            try:
                price = float(input("Enter price (Rs.): "))
                if price <= 0:
                    print("Error: Price must be greater than zero.")
                    continue
            except ValueError:
                print("Error: Invalid number entered for price.")
                continue
            station = input("Enter preparation station: ").strip() or "Main Kitchen"

            new_item = add_food_item(name, cat, price, station, menu_items)
            if new_item:
                action_stack.push({
                    "action_type": "ADD_MENU_ITEM",
                    "order_id": new_item["food_id"],
                    "description": f"Added item '{new_item['name']}' to menu",
                    "item_ref": new_item
                })

        # 3. Update Existing Food Item
        elif choice == "3":
            print("\n--- UPDATE FOOD ITEM ---")
            try:
                fid = int(input("Enter Food ID to update: "))
            except ValueError:
                print("Error: Invalid Food ID.")
                continue

            food = find_food_by_id(fid, menu_items)
            if not food:
                print(f"Error: Food ID {fid} does not exist.")
                continue

            print(f"Current details: {food}")
            new_name = input("Enter new name (leave blank to keep current): ").strip() or None
            new_cat = input("Enter new category (leave blank to keep current): ").strip() or None
            p_str = input("Enter new price (leave blank to keep current): ").strip()
            new_price = float(p_str) if p_str else None
            new_station = input("Enter new prep station (leave blank to keep current): ").strip() or None

            update_food_item(fid, new_name, new_cat, new_price, new_station, menu_items)

        # 4. Delete Food Item
        elif choice == "4":
            print("\n--- DELETE FOOD ITEM ---")
            try:
                fid = int(input("Enter Food ID to delete: "))
                delete_food_item(fid, menu_items)
            except ValueError:
                print("Error: Invalid Food ID.")

        # 5. Search Food Item (Linear Search)
        elif choice == "5":
            print("\n--- SEARCH FOOD ITEM (LINEAR SEARCH) ---")
            print("1. Search by Food ID")
            print("2. Search by Item Name Keyword")
            sub = input("Enter sub-choice (1 or 2): ").strip()

            if sub == "1":
                try:
                    fid = int(input("Enter Food ID: "))
                    result = linear_search_food_by_id(menu_items, fid)
                    if result:
                        print(f"\nFood Found: #{result['food_id']} - {result['name']} | "
                              f"Category: {result['category']} | Price: Rs. {result['price']:.2f} | "
                              f"Station: {result['station']}")
                    else:
                        print(f"Food ID {fid} not found in the menu.")
                except ValueError:
                    print("Error: Invalid Food ID.")

            elif sub == "2":
                keyword = input("Enter name keyword: ").strip()
                results = linear_search_food_by_name(menu_items, keyword)
                if results:
                    print(f"\nFound {len(results)} matching item(s):")
                    display_menu(results)
                else:
                    print(f"No food items found matching '{keyword}'.")

        # 6. Sort Food Items by Price (Bubble Sort)
        elif choice == "6":
            print("\n--- SORT FOOD ITEMS BY PRICE (BUBBLE SORT) ---")
            order_choice = input("Sort order: (1) Lowest to Highest, (2) Highest to Lowest [default 1]: ").strip()
            asc = (order_choice != "2")
            sorted_items = bubble_sort_food_by_price(menu_items, ascending=asc)
            print(f"\nMenu Items Sorted by Price ({'Ascending' if asc else 'Descending'}):")
            display_menu(sorted_items)

        # 7. Place New Customer Order
        elif choice == "7":
            print("\n--- PLACE NEW CUSTOMER ORDER ---")
            cust_name = input("Enter customer name: ").strip()
            if not cust_name:
                print("Error: Customer name cannot be empty.")
                continue

            phone = input("Enter customer phone/token: ").strip() or "N/A"

            print("\nAvailable Menu:")
            display_menu(menu_items)

            items_to_order = []
            while True:
                try:
                    f_id_input = input("Enter Food ID to add to order (or 'done' to finish): ").strip()
                    if f_id_input.lower() == "done":
                        break
                    f_id = int(f_id_input)
                    food_item = find_food_by_id(f_id, menu_items)
                    if not food_item:
                        print(f"Food ID {f_id} not found in menu. Try again.")
                        continue

                    qty = int(input(f"Enter quantity for '{food_item['name']}': "))
                    if qty <= 0:
                        print("Quantity must be positive.")
                        continue

                    items_to_order.append({
                        "food_id": food_item["food_id"],
                        "name": food_item["name"],
                        "quantity": qty,
                        "price": food_item["price"]
                    })
                    print(f"Added: {qty}x {food_item['name']}")
                except ValueError:
                    print("Invalid input. Please enter valid numeric values.")

            if not items_to_order:
                print("Order cancelled. No items were selected.")
                continue

            print("\nSelect Order Priority:")
            print("1 = VIP / Urgent Catering")
            print("2 = Express / Takeaway")
            print("3 = Normal Dining (Standard)")
            try:
                pri = int(input("Enter priority (1-3) [default 3]: ").strip() or "3")
                if pri not in (1, 2, 3):
                    pri = 3
            except ValueError:
                pri = 3

            new_order = create_order(cust_name, phone, items_to_order, priority=pri, orders_list=initial_orders)

            if new_order:
                # Add to Linked List (Active Orders)
                order_list.add_order(new_order)
                # Enqueue into FIFO Queue for Kitchen
                order_queue.enqueue(new_order)
                # Enqueue into Priority Queue
                priority_queue.enqueue(new_order, new_order["priority"])
                # Index in Binary Search Tree
                order_tree.insert(new_order["order_id"], new_order)
                # Push to Action Stack for Undo
                action_stack.push({
                    "action_type": "PLACE_ORDER",
                    "order_id": new_order["order_id"],
                    "description": f"Placed order for {new_order['customer_name']}",
                    "order_ref": new_order
                })

                display_order_details(new_order)

        # 8. Display Active Orders (Linked List)
        elif choice == "8":
            print("\n--- ACTIVE ORDERS (SINGLY LINKED LIST) ---")
            order_list.display_orders()

        # 9. Process Next Order in Kitchen (FIFO Queue)
        elif choice == "9":
            print("\n--- KITCHEN ORDER PROCESSING (FIFO QUEUE) ---")
            print("1. View Next Order in Line (Peek)")
            print("2. Dispatch / Prepare Next Order (Dequeue)")
            print("3. View All Waiting Orders in Queue")
            sub = input("Enter sub-choice (1-3): ").strip()

            if sub == "1":
                next_order = order_queue.peek()
                if next_order:
                    print(f"\nNext Order in Line: Order #{next_order['order_id']} for {next_order['customer_name']} "
                          f"(Amount: Rs. {next_order['total_amount']:.2f})")
                else:
                    print("No orders waiting in queue.")

            elif sub == "2":
                served = order_queue.dequeue()
                if served:
                    served["status"] = "Completed"
                    order_list.update_status(served["order_id"], "Completed")
                    print(f"\nOrder #{served['order_id']} for {served['customer_name']} processed and dispatched!")
                    action_stack.push({
                        "action_type": "PROCESS_ORDER",
                        "order_id": served["order_id"],
                        "description": f"Completed order #{served['order_id']}",
                        "order_ref": served
                    })
                else:
                    print("Queue is empty.")

            elif sub == "3":
                order_queue.display()

        # 10. Manage Priority Queue (VIP / Express)
        elif choice == "10":
            print("\n--- PRIORITY QUEUE MANAGEMENT ---")
            print("1. Display All Orders by Priority Rank")
            print("2. Serve Next Highest-Priority Order")
            print("3. Add Urgent / VIP Expedite Order")
            sub = input("Enter sub-choice (1-3): ").strip()

            if sub == "1":
                priority_queue.display()

            elif sub == "2":
                served = priority_queue.dequeue()
                if served:
                    print(f"\nServing Highest Priority Order: #{served['order_id']} for {served['customer_name']} "
                          f"(Priority {served.get('priority')})")
                    served["status"] = "Completed"
                    order_list.update_status(served["order_id"], "Completed")
                else:
                    print("Priority queue is empty.")

            elif sub == "3":
                try:
                    oid = int(input("Enter existing Order ID to expedite: "))
                    target = linear_search_order_by_id(initial_orders, oid)
                    if target:
                        new_p = int(input("Enter new priority (1=VIP, 2=Express): "))
                        if new_p in (1, 2):
                            target["priority"] = new_p
                            priority_queue.enqueue(target, new_p)
                            print(f"Order #{oid} expedited with Priority {new_p}.")
                        else:
                            print("Invalid priority.")
                    else:
                        print("Order ID not found.")
                except ValueError:
                    print("Error: Invalid numeric input.")

        # 11. Undo Last Order Action (Stack LIFO)
        elif choice == "11":
            print("\n--- UNDO ORDER ACTION (STACK LIFO) ---")
            print("1. Undo Most Recent Action")
            print("2. Inspect Top of Action Stack (Peek)")
            print("3. View Entire Action History Stack")
            sub = input("Enter sub-choice (1-3): ").strip()

            if sub == "1":
                undone = action_stack.pop()
                if undone:
                    act_type = undone.get("action_type")
                    oid = undone.get("order_id")
                    print(f"Undone Action: [{act_type}] Order #{oid} - {undone.get('description')}")

                    if act_type == "PLACE_ORDER":
                        order_list.delete_order(oid)
                        order_ref = undone.get("order_ref")
                        if order_ref in initial_orders:
                            initial_orders.remove(order_ref)
                        print(f"Order #{oid} removed from active records.")

                    elif act_type == "PROCESS_ORDER":
                        order_ref = undone.get("order_ref")
                        if order_ref:
                            order_ref["status"] = "Pending"
                            order_list.update_status(oid, "Pending")
                            order_queue.enqueue(order_ref)
                            print(f"Order #{oid} reverted to Pending and returned to queue.")

                    elif act_type == "ADD_MENU_ITEM":
                        itm = undone.get("item_ref")
                        if itm in menu_items:
                            menu_items.remove(itm)
                            print(f"Menu item '{itm['name']}' removed.")
                else:
                    print("Nothing to undo.")

            elif sub == "2":
                top = action_stack.peek()
                if top:
                    print(f"Top Action in Stack: [{top.get('action_type')}] Order #{top.get('order_id')} - {top.get('description')}")
                else:
                    print("Action stack is empty.")

            elif sub == "3":
                action_stack.display()

        # 12. Search Order by ID using BST
        elif choice == "12":
            print("\n--- SEARCH ORDER USING BINARY SEARCH TREE (BST) ---")
            print("1. Display All Order IDs in Sorted Order (Inorder Traversal)")
            print("2. Search Order by Order ID (O(log n) Lookup)")
            sub = input("Enter sub-choice (1 or 2): ").strip()

            if sub == "1":
                order_tree.inorder()

            elif sub == "2":
                try:
                    search_id = int(input("Enter Order ID to search: "))
                    node, steps, path = order_tree.search_with_path(search_id)
                    if node:
                        print(f"\nSuccess: Order #{search_id} found in BST!")
                        print(f"Comparisons required: {steps}")
                        print(f"BST Search path: {' -> '.join(map(str, path))}")
                        if node.order_data:
                            display_order_details(node.order_data)
                    else:
                        print(f"\nOrder #{search_id} not found in BST.")
                        print(f"Comparisons before terminating: {steps}")
                        print(f"Search path checked: {' -> '.join(map(str, path)) if path else 'Empty Tree'}")
                except ValueError:
                    print("Error: Invalid Order ID.")

        # 13. Sort Orders by Total Bill Amount (Insertion Sort)
        elif choice == "13":
            print("\n--- SORT ORDERS BY AMOUNT (INSERTION SORT) ---")
            order_choice = input("Sort order: (1) Lowest to Highest, (2) Highest to Lowest [default 1]: ").strip()
            asc = (order_choice != "2")
            sorted_orders = insertion_sort_orders_by_amount(initial_orders, ascending=asc)
            print(f"\nOrders Sorted by Total Bill Amount ({'Ascending' if asc else 'Descending'}):")
            display_all_orders(sorted_orders)

        # 14. Food Counter Network Routing (Graph BFS & DFS)
        elif choice == "14":
            print("\n--- FOOD COUNTER & PREPARATION NETWORK (GRAPH) ---")
            canteen_graph.display_graph()
            start_node = input("\nEnter starting counter/station [default 'Billing Desk']: ").strip() or "Billing Desk"
            canteen_graph.bfs(start_node)
            canteen_graph.dfs(start_node)

        # 15. View Sales & Operations Summary
        elif choice == "15":
            print("\n--- CANTEEN OPERATIONS & SALES REPORT ---")
            total_orders_count = len(initial_orders)
            total_revenue = sum(o.get("total_amount", 0.0) for o in initial_orders)
            active_count = sum(1 for o in initial_orders if o.get("status") in ("Pending", "Preparing"))
            completed_count = sum(1 for o in initial_orders if o.get("status") == "Completed")
            print(f" Total Orders Handled : {total_orders_count}")
            print(f" Active Orders in Prep : {active_count}")
            print(f" Completed Orders      : {completed_count}")
            print(f" Gross Revenue         : Rs. {total_revenue:.2f}")
            if total_orders_count > 0:
                print(f" Average Order Value   : Rs. {total_revenue / total_orders_count:.2f}")
            display_all_orders(initial_orders)

        # 16. Exit Application
        elif choice == "16":
            print("\nThank you for using the Food Court / Canteen Order Management System!")
            print("Project by PATEL MADHAV VAIBHAVKUMAR (ADT26COMM0727)")
            break

        else:
            print("Invalid choice! Please choose an option between 1 and 16.")


if __name__ == "__main__":
    main()
