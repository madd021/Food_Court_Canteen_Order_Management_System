"""
Food Court / Canteen Order Management System - Tkinter GUI
Student Name: PATEL MADHAV VAIBHAVKUMAR
Roll Number: ADT26COMM0727
Subject: Data Structure Using Python (26MCAC102)

Comprehensive, modern Tkinter GUI implementing:
- Dashboard (KPIs, active status, quick actions)
- Food Menu (Display, Add, Update, Delete, Linear Search, Bubble Sort)
- Place Order (Interactive Cart, Bill Calculation, Auto Order ID, Priority selection)
- Manage Orders (Linked List Active Orders, FIFO Kitchen Queue, Priority Queue, Undo Stack)
- Search Orders (BST Logarithmic Search vs Linear Search with visual comparison)
- Food Counter Network (Graph representation with BFS and DFS Visual Traversal)
- Sales Report (Financial KPIs, Category breakdown, Insertion Sort on orders)
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import datetime

from data.sample_data import menu_items, initial_orders
from canteen.canteen_functions import (
    find_food_by_id,
    add_food_item,
    update_food_item,
    delete_food_item,
    create_order
)
from canteen.search_sort import (
    linear_search_food_by_id,
    linear_search_food_by_name,
    linear_search_order_by_id,
    bubble_sort_food_by_price,
    bubble_sort_food_by_name,
    insertion_sort_orders_by_amount
)
from structure.linked_list import OrderLinkedList
from structure.queue import OrderQueue
from structure.priority_queue import OrderPriorityQueue
from structure.stack import OrderStack
from structure.binary_search_tree import BinarySearchTree
from structure.graph import CanteenGraph


# ==========================================================
# APPLICATION GLOBAL STATE & DATA STRUCTURES
# ==========================================================

active_menu = [item.copy() for item in menu_items]
active_orders_list = [o.copy() for o in initial_orders]

order_linked_list = OrderLinkedList()
kitchen_fifo_queue = OrderQueue()
vip_priority_queue = OrderPriorityQueue()
undo_action_stack = OrderStack()
order_bst = BinarySearchTree()
counter_graph = CanteenGraph()


def setup_graph_data():
    """Build the canteen counter connection graph."""
    global counter_graph
    counter_graph = CanteenGraph()
    counter_graph.add_connection("Billing Desk", "Beverage Counter")
    counter_graph.add_connection("Billing Desk", "Snack Counter")
    counter_graph.add_connection("Billing Desk", "Burger Station")
    counter_graph.add_connection("Burger Station", "Pizza Station")
    counter_graph.add_connection("Snack Counter", "Dosa Counter")
    counter_graph.add_connection("Pizza Station", "Chinese Wok")
    counter_graph.add_connection("Dosa Counter", "Meals Counter")
    counter_graph.add_connection("Chinese Wok", "Pickup & Delivery Counter")
    counter_graph.add_connection("Meals Counter", "Pickup & Delivery Counter")


def sync_all_data_structures():
    """Synchronize all data structures with active_orders_list."""
    global order_linked_list, kitchen_fifo_queue, vip_priority_queue, order_bst

    order_linked_list = OrderLinkedList()
    kitchen_fifo_queue = OrderQueue()
    vip_priority_queue = OrderPriorityQueue()
    order_bst = BinarySearchTree()

    for order in active_orders_list:
        order_linked_list.add_order(order)
        order_bst.insert(order["order_id"], order)
        if order.get("status") in ("Pending", "Preparing"):
            kitchen_fifo_queue.enqueue(order)
            vip_priority_queue.enqueue(order, order.get("priority", 3))


# Initial setup
setup_graph_data()
sync_all_data_structures()


# ==========================================================
# TKINTER GUI APPLICATION CLASS
# ==========================================================

class CanteenApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Food Court / Canteen Order Management System - Patel Madhav Vaibhavkumar (ADT26COMM0727)")
        self.root.geometry("1260x820")
        self.root.minsize(1050, 700)
        self.root.configure(bg="#0f172a")

        self.cart_items = []  # Items currently in cart for Place Order

        self._configure_styles()
        self._build_header()
        self._build_notebook()

    def _configure_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        # Tab styling
        style.configure("TNotebook", background="#0f172a", borderwidth=0)
        style.configure("TNotebook.Tab",
                        font=("Segoe UI", 11, "bold"),
                        padding=[18, 9],
                        background="#1e293b",
                        foreground="#94a3b8")
        style.map("TNotebook.Tab",
                  background=[("selected", "#ea580c")],
                  foreground=[("selected", "#ffffff")])

        # Treeview styling
        style.configure("Treeview",
                        background="#ffffff",
                        foreground="#0f172a",
                        fieldbackground="#ffffff",
                        rowheight=28,
                        font=("Segoe UI", 10))
        style.configure("Treeview.Heading",
                        font=("Segoe UI", 10, "bold"),
                        background="#e2e8f0",
                        foreground="#1e293b")
        style.map("Treeview",
                  background=[("selected", "#fdba74")],
                  foreground=[("selected", "#7c2d12")])

    def _build_header(self):
        header_frame = tk.Frame(self.root, bg="#1e293b", height=85)
        header_frame.pack(fill="x", side="top")

        title_lbl = tk.Label(header_frame,
                             text="🍽️ FOOD COURT / CANTEEN ORDER MANAGEMENT SYSTEM",
                             font=("Segoe UI", 17, "bold"),
                             fg="#f8fafc", bg="#1e293b")
        title_lbl.pack(anchor="w", padx=25, pady=(12, 2))

        sub_lbl = tk.Label(header_frame,
                           text="Student: PATEL MADHAV VAIBHAVKUMAR  |  Roll No: ADT26COMM0727  |  Subject: Data Structure Using Python (26MCAC102)",
                           font=("Segoe UI", 10),
                           fg="#fb923c", bg="#1e293b")
        sub_lbl.pack(anchor="w", padx=25, pady=(0, 10))

    def _build_notebook(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=12, pady=12)

        # Tab 1: Dashboard
        self.tab_dashboard = tk.Frame(self.notebook, bg="#f8fafc")
        self.notebook.add(self.tab_dashboard, text="📊 Dashboard")
        self._setup_dashboard_tab()

        # Tab 2: Food Menu
        self.tab_menu = tk.Frame(self.notebook, bg="#f8fafc")
        self.notebook.add(self.tab_menu, text="📜 Food Menu")
        self._setup_menu_tab()

        # Tab 3: Place Order
        self.tab_order = tk.Frame(self.notebook, bg="#f8fafc")
        self.notebook.add(self.tab_order, text="🛒 Place Order")
        self._setup_place_order_tab()

        # Tab 4: Manage Orders
        self.tab_manage = tk.Frame(self.notebook, bg="#f8fafc")
        self.notebook.add(self.tab_manage, text="📋 Manage Orders")
        self._setup_manage_orders_tab()

        # Tab 5: Search Orders
        self.tab_search = tk.Frame(self.notebook, bg="#f8fafc")
        self.notebook.add(self.tab_search, text="🔍 Search Orders")
        self._setup_search_orders_tab()

        # Tab 6: Food Counter Network
        self.tab_network = tk.Frame(self.notebook, bg="#f8fafc")
        self.notebook.add(self.tab_network, text="🗺️ Counter Network")
        self._setup_counter_network_tab()

        # Tab 7: Sales Report
        self.tab_report = tk.Frame(self.notebook, bg="#f8fafc")
        self.notebook.add(self.tab_report, text="📈 Sales Report")
        self._setup_sales_report_tab()

    # ==========================================================
    # TAB 1: DASHBOARD
    # ==========================================================
    def _setup_dashboard_tab(self):
        # Top KPI Cards Frame
        kpi_frame = tk.Frame(self.tab_dashboard, bg="#f8fafc")
        kpi_frame.pack(fill="x", padx=20, pady=15)

        self.card_menu_lbl = self._create_kpi_card(kpi_frame, "Total Menu Items", "8", "#0284c7", 0)
        self.card_active_lbl = self._create_kpi_card(kpi_frame, "Active Orders", "3", "#ea580c", 1)
        self.card_queue_lbl = self._create_kpi_card(kpi_frame, "Kitchen Queue", "3", "#d97706", 2)
        self.card_revenue_lbl = self._create_kpi_card(kpi_frame, "Total Revenue", "Rs. 785.00", "#16a34a", 3)

        # Quick Actions Frame
        action_bar = tk.LabelFrame(self.tab_dashboard, text="⚡ Quick Operations",
                                   font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#1e293b", padx=15, pady=10)
        action_bar.pack(fill="x", padx=20, pady=(0, 15))

        btn_place = tk.Button(action_bar, text="➕ Place New Order", font=("Segoe UI", 10, "bold"),
                              bg="#ea580c", fg="white", padx=12, pady=6, relief="flat", cursor="hand2",
                              command=lambda: self.notebook.select(self.tab_order))
        btn_place.pack(side="left", padx=6)

        btn_process = tk.Button(action_bar, text="🍳 Process Next Kitchen Order", font=("Segoe UI", 10, "bold"),
                                bg="#2563eb", fg="white", padx=12, pady=6, relief="flat", cursor="hand2",
                                command=self._action_process_next_fifo)
        btn_process.pack(side="left", padx=6)

        btn_undo = tk.Button(action_bar, text="↩️ Undo Last Action", font=("Segoe UI", 10, "bold"),
                             bg="#475569", fg="white", padx=12, pady=6, relief="flat", cursor="hand2",
                             command=self._action_undo_stack)
        btn_undo.pack(side="left", padx=6)

        btn_refresh = tk.Button(action_bar, text="🔄 Refresh Dashboard", font=("Segoe UI", 10),
                                bg="#e2e8f0", fg="#1e293b", padx=12, pady=6, relief="flat", cursor="hand2",
                                command=self.refresh_dashboard)
        btn_refresh.pack(side="right", padx=6)

        # Overview Grid
        content_frame = tk.Frame(self.tab_dashboard, bg="#f8fafc")
        content_frame.pack(fill="both", expand=True, padx=20, pady=(0, 15))

        # Left: Recent Orders
        left_box = tk.LabelFrame(content_frame, text="📋 Recent Orders (Linked List Active)",
                                 font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#1e293b", padx=10, pady=10)
        left_box.pack(side="left", fill="both", expand=True, padx=(0, 10))

        cols = ("ID", "Customer", "Amount", "Status", "Priority")
        self.dash_orders_tree = ttk.Treeview(left_box, columns=cols, show="headings", height=12)
        for col in cols:
            self.dash_orders_tree.heading(col, text=col)
            self.dash_orders_tree.column(col, width=90, anchor="center")
        self.dash_orders_tree.column("Customer", width=140, anchor="w")
        self.dash_orders_tree.pack(fill="both", expand=True)

        # Right: Kitchen Queue (FIFO Preview)
        right_box = tk.LabelFrame(content_frame, text="⏳ Kitchen Queue Preview (FIFO)",
                                  font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#1e293b", padx=10, pady=10)
        right_box.pack(side="right", fill="both", expand=True, padx=(10, 0))

        q_cols = ("Position", "Order ID", "Customer", "Items", "Status")
        self.dash_queue_tree = ttk.Treeview(right_box, columns=q_cols, show="headings", height=12)
        for col in q_cols:
            self.dash_queue_tree.heading(col, text=col)
            self.dash_queue_tree.column(col, width=95, anchor="center")
        self.dash_queue_tree.column("Customer", width=130, anchor="w")
        self.dash_queue_tree.pack(fill="both", expand=True)

        self.refresh_dashboard()

    def _create_kpi_card(self, parent, title, value, color, col_idx):
        card = tk.Frame(parent, bg="white", relief="ridge", bd=1, padx=18, pady=14)
        card.grid(row=0, column=col_idx, sticky="nsew", padx=6)
        parent.grid_columnconfigure(col_idx, weight=1)

        t_lbl = tk.Label(card, text=title.upper(), font=("Segoe UI", 9, "bold"), fg="#64748b", bg="white")
        t_lbl.pack(anchor="w")

        v_lbl = tk.Label(card, text=value, font=("Segoe UI", 18, "bold"), fg=color, bg="white")
        v_lbl.pack(anchor="w", pady=(6, 0))
        return v_lbl

    def refresh_dashboard(self):
        """Update KPI values and dashboard overview trees."""
        total_items = len(active_menu)
        active_cnt = sum(1 for o in active_orders_list if o.get("status") in ("Pending", "Preparing"))
        queue_cnt = kitchen_fifo_queue.size()
        total_rev = sum(o.get("total_amount", 0.0) for o in active_orders_list)

        self.card_menu_lbl.config(text=str(total_items))
        self.card_active_lbl.config(text=str(active_cnt))
        self.card_queue_lbl.config(text=str(queue_cnt))
        self.card_revenue_lbl.config(text=f"Rs. {total_rev:.2f}")

        # Refresh Recent Orders tree
        for item in self.dash_orders_tree.get_children():
            self.dash_orders_tree.delete(item)
        for o in reversed(active_orders_list[-10:]):
            pri_name = {1: "1 - VIP", 2: "2 - Express", 3: "3 - Normal"}.get(o.get("priority", 3), "Normal")
            self.dash_orders_tree.insert("", "end", values=(
                f"#{o.get('order_id')}",
                o.get('customer_name'),
                f"Rs. {o.get('total_amount', 0.0):.2f}",
                o.get('status', 'Pending'),
                pri_name
            ))

        # Refresh Kitchen Queue tree
        for item in self.dash_queue_tree.get_children():
            self.dash_queue_tree.delete(item)
        for idx, o in enumerate(kitchen_fifo_queue.queue, 1):
            items_str = f"{len(o.get('items', []))} item(s)"
            self.dash_queue_tree.insert("", "end", values=(
                f"#{idx} in line",
                f"#{o.get('order_id')}",
                o.get('customer_name'),
                items_str,
                o.get('status', 'Pending')
            ))

    # ==========================================================
    # TAB 2: FOOD MENU MANAGEMENT
    # ==========================================================
    def _setup_menu_tab(self):
        # Top toolbar
        toolbar = tk.Frame(self.tab_menu, bg="#ffffff", padx=15, pady=12, relief="ridge", bd=1)
        toolbar.pack(fill="x", padx=15, pady=12)

        # Search box (Linear Search)
        tk.Label(toolbar, text="🔍 Search Menu:", font=("Segoe UI", 10, "bold"), bg="white", fg="#1e293b").pack(side="left", padx=(0, 6))
        self.menu_search_var = tk.StringVar()
        search_entry = ttk.Entry(toolbar, textvariable=self.menu_search_var, width=20, font=("Segoe UI", 10))
        search_entry.pack(side="left", padx=4)

        btn_search = tk.Button(toolbar, text="Search (Linear)", font=("Segoe UI", 9, "bold"),
                               bg="#0284c7", fg="white", padx=8, pady=4, relief="flat", cursor="hand2",
                               command=self._action_menu_linear_search)
        btn_search.pack(side="left", padx=4)

        btn_clear_search = tk.Button(toolbar, text="Reset", font=("Segoe UI", 9),
                                     bg="#e2e8f0", fg="#1e293b", padx=8, pady=4, relief="flat", cursor="hand2",
                                     command=self.populate_menu_tree)
        btn_clear_search.pack(side="left", padx=4)

        # Sorting Buttons (Bubble Sort)
        tk.Label(toolbar, text="|  Sort (Bubble Sort):", font=("Segoe UI", 10, "bold"), bg="white", fg="#475569").pack(side="left", padx=(15, 6))

        btn_sort_asc = tk.Button(toolbar, text="Price: Low → High", font=("Segoe UI", 9),
                                 bg="#f1f5f9", fg="#0f172a", padx=8, pady=4, relief="flat", cursor="hand2",
                                 command=lambda: self._sort_menu_bubble(True))
        btn_sort_asc.pack(side="left", padx=3)

        btn_sort_desc = tk.Button(toolbar, text="Price: High → Low", font=("Segoe UI", 9),
                                  bg="#f1f5f9", fg="#0f172a", padx=8, pady=4, relief="flat", cursor="hand2",
                                  command=lambda: self._sort_menu_bubble(False))
        btn_sort_desc.pack(side="left", padx=3)

        btn_sort_name = tk.Button(toolbar, text="Alphabetical", font=("Segoe UI", 9),
                                  bg="#f1f5f9", fg="#0f172a", padx=8, pady=4, relief="flat", cursor="hand2",
                                  command=self._sort_menu_by_name)
        btn_sort_name.pack(side="left", padx=3)

        # Add Item Button
        btn_add = tk.Button(toolbar, text="➕ Add Food Item", font=("Segoe UI", 9, "bold"),
                            bg="#16a34a", fg="white", padx=10, pady=4, relief="flat", cursor="hand2",
                            command=self._action_add_menu_dialog)
        btn_add.pack(side="right", padx=4)

        # Main Layout: Table on left, Details/Action on right
        paned = tk.Frame(self.tab_menu, bg="#f8fafc")
        paned.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        # Menu Table
        tree_frame = tk.Frame(paned, bg="white", relief="ridge", bd=1)
        tree_frame.pack(side="left", fill="both", expand=True)

        m_cols = ("ID", "Name", "Category", "Price", "Station")
        self.menu_tree = ttk.Treeview(tree_frame, columns=m_cols, show="headings", selectmode="browse")
        self.menu_tree.heading("ID", text="Food ID")
        self.menu_tree.heading("Name", text="Food Item Name")
        self.menu_tree.heading("Category", text="Category")
        self.menu_tree.heading("Price", text="Price (Rs.)")
        self.menu_tree.heading("Station", text="Preparation Station")

        self.menu_tree.column("ID", width=70, anchor="center")
        self.menu_tree.column("Name", width=220, anchor="w")
        self.menu_tree.column("Category", width=120, anchor="center")
        self.menu_tree.column("Price", width=100, anchor="center")
        self.menu_tree.column("Station", width=170, anchor="w")

        m_scroll = ttk.Scrollbar(tree_frame, orient="vertical", command=self.menu_tree.yview)
        self.menu_tree.configure(yscrollcommand=m_scroll.set)
        self.menu_tree.pack(side="left", fill="both", expand=True)
        m_scroll.pack(side="right", fill="y")

        # Right control panel for selected item
        ctrl_frame = tk.LabelFrame(paned, text="⚙️ Selected Item Actions",
                                   font=("Segoe UI", 11, "bold"), bg="white", fg="#1e293b", padx=15, pady=15, width=280)
        ctrl_frame.pack(side="right", fill="y", padx=(15, 0))
        ctrl_frame.pack_propagate(False)

        tk.Label(ctrl_frame, text="Select an item from the menu table to update or delete.",
                 font=("Segoe UI", 9), fg="#64748b", bg="white", wraplength=230, justify="left").pack(anchor="w", pady=(0, 15))

        btn_edit = tk.Button(ctrl_frame, text="✏️ Edit / Update Item", font=("Segoe UI", 10, "bold"),
                             bg="#2563eb", fg="white", pady=7, relief="flat", cursor="hand2",
                             command=self._action_update_menu_dialog)
        btn_edit.pack(fill="x", pady=6)

        btn_del = tk.Button(ctrl_frame, text="🗑️ Delete Item", font=("Segoe UI", 10, "bold"),
                            bg="#dc2626", fg="white", pady=7, relief="flat", cursor="hand2",
                            command=self._action_delete_menu_item)
        btn_del.pack(fill="x", pady=6)

        self.populate_menu_tree()

    def populate_menu_tree(self, items=None):
        """Populate the menu treeview with the current items."""
        if items is None:
            items = active_menu
        for row in self.menu_tree.get_children():
            self.menu_tree.delete(row)
        for food in items:
            self.menu_tree.insert("", "end", values=(
                f"#{food.get('food_id')}",
                food.get('name'),
                food.get('category'),
                f"Rs. {food.get('price', 0.0):.2f}",
                food.get('station', 'Main Kitchen')
            ))

    def _action_menu_linear_search(self):
        query = self.menu_search_var.get().strip()
        if not query:
            self.populate_menu_tree()
            return

        # Check if user entered an ID or name
        if query.isdigit():
            target_id = int(query)
            res = linear_search_food_by_id(active_menu, target_id)
            if res:
                self.populate_menu_tree([res])
                messagebox.showinfo("Linear Search Result", f"Found food item #{target_id}: {res['name']} (Price: Rs. {res['price']:.2f})")
            else:
                self.populate_menu_tree([])
                messagebox.showwarning("Linear Search", f"No food item found with ID {target_id}.")
        else:
            results = linear_search_food_by_name(active_menu, query)
            self.populate_menu_tree(results)
            if not results:
                messagebox.showinfo("Linear Search", f"No food items found matching '{query}'.")

    def _sort_menu_bubble(self, ascending=True):
        sorted_list = bubble_sort_food_by_price(active_menu, ascending=ascending)
        self.populate_menu_tree(sorted_list)
        order_text = "Lowest to Highest" if ascending else "Highest to Lowest"
        messagebox.showinfo("Bubble Sort", f"Menu successfully sorted by Price ({order_text}) using Bubble Sort algorithm.")

    def _sort_menu_by_name(self):
        sorted_list = bubble_sort_food_by_name(active_menu)
        self.populate_menu_tree(sorted_list)
        messagebox.showinfo("Bubble Sort", "Menu successfully sorted alphabetically by Item Name using Bubble Sort.")

    def _action_add_menu_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Add New Food Item")
        dialog.geometry("420x360")
        dialog.configure(bg="#f8fafc")
        dialog.grab_set()

        tk.Label(dialog, text="Add New Menu Item", font=("Segoe UI", 13, "bold"), bg="#f8fafc", fg="#1e293b").pack(pady=(15, 12))

        form = tk.Frame(dialog, bg="#f8fafc", padx=25)
        form.pack(fill="both", expand=True)

        tk.Label(form, text="Item Name:", font=("Segoe UI", 10), bg="#f8fafc").grid(row=0, column=0, sticky="w", pady=6)
        name_ent = ttk.Entry(form, width=25, font=("Segoe UI", 10))
        name_ent.grid(row=0, column=1, pady=6)

        tk.Label(form, text="Category:", font=("Segoe UI", 10), bg="#f8fafc").grid(row=1, column=0, sticky="w", pady=6)
        cat_cb = ttk.Combobox(form, values=["Fast Food", "Beverages", "South Indian", "Chinese", "Snacks", "Meals", "Dessert"], width=23, font=("Segoe UI", 10))
        cat_cb.set("Fast Food")
        cat_cb.grid(row=1, column=1, pady=6)

        tk.Label(form, text="Price (Rs.):", font=("Segoe UI", 10), bg="#f8fafc").grid(row=2, column=0, sticky="w", pady=6)
        price_ent = ttk.Entry(form, width=25, font=("Segoe UI", 10))
        price_ent.grid(row=2, column=1, pady=6)

        tk.Label(form, text="Station:", font=("Segoe UI", 10), bg="#f8fafc").grid(row=3, column=0, sticky="w", pady=6)
        station_cb = ttk.Combobox(form, values=["Burger Station", "Pizza Station", "Beverage Counter", "Dosa Counter", "Chinese Wok", "Snack Counter", "Meals Counter"], width=23, font=("Segoe UI", 10))
        station_cb.set("Main Kitchen")
        station_cb.grid(row=3, column=1, pady=6)

        def save():
            name = name_ent.get().strip()
            cat = cat_cb.get().strip()
            p_val = price_ent.get().strip()
            station = station_cb.get().strip()

            new_food = add_food_item(name, cat, p_val, station, active_menu)
            if new_food:
                undo_action_stack.push({
                    "action_type": "ADD_MENU_ITEM",
                    "order_id": new_food["food_id"],
                    "description": f"Added '{new_food['name']}' to menu",
                    "item_ref": new_food
                })
                self.populate_menu_tree()
                self._update_order_tab_menu()
                self.refresh_dashboard()
                dialog.destroy()
                messagebox.showinfo("Success", f"Food item #{new_food['food_id']} ('{name}') added to menu!")

        btn_save = tk.Button(dialog, text="Save Food Item", font=("Segoe UI", 10, "bold"),
                             bg="#16a34a", fg="white", padx=15, pady=6, relief="flat", cursor="hand2", command=save)
        btn_save.pack(pady=(0, 20))

    def _action_update_menu_dialog(self):
        sel = self.menu_tree.selection()
        if not sel:
            messagebox.showwarning("Select Item", "Please select a food item from the menu table to update.")
            return

        val = self.menu_tree.item(sel[0], "values")
        food_id = int(val[0].replace("#", ""))
        food = find_food_by_id(food_id, active_menu)
        if not food:
            return

        dialog = tk.Toplevel(self.root)
        dialog.title(f"Update Food Item #{food_id}")
        dialog.geometry("420x360")
        dialog.configure(bg="#f8fafc")
        dialog.grab_set()

        tk.Label(dialog, text=f"Update Food Item #{food_id}", font=("Segoe UI", 13, "bold"), bg="#f8fafc", fg="#1e293b").pack(pady=(15, 12))

        form = tk.Frame(dialog, bg="#f8fafc", padx=25)
        form.pack(fill="both", expand=True)

        tk.Label(form, text="Item Name:", font=("Segoe UI", 10), bg="#f8fafc").grid(row=0, column=0, sticky="w", pady=6)
        name_ent = ttk.Entry(form, width=25, font=("Segoe UI", 10))
        name_ent.insert(0, food["name"])
        name_ent.grid(row=0, column=1, pady=6)

        tk.Label(form, text="Category:", font=("Segoe UI", 10), bg="#f8fafc").grid(row=1, column=0, sticky="w", pady=6)
        cat_cb = ttk.Combobox(form, values=["Fast Food", "Beverages", "South Indian", "Chinese", "Snacks", "Meals", "Dessert"], width=23, font=("Segoe UI", 10))
        cat_cb.set(food.get("category", "General"))
        cat_cb.grid(row=1, column=1, pady=6)

        tk.Label(form, text="Price (Rs.):", font=("Segoe UI", 10), bg="#f8fafc").grid(row=2, column=0, sticky="w", pady=6)
        price_ent = ttk.Entry(form, width=25, font=("Segoe UI", 10))
        price_ent.insert(0, str(food["price"]))
        price_ent.grid(row=2, column=1, pady=6)

        tk.Label(form, text="Station:", font=("Segoe UI", 10), bg="#f8fafc").grid(row=3, column=0, sticky="w", pady=6)
        station_cb = ttk.Combobox(form, values=["Burger Station", "Pizza Station", "Beverage Counter", "Dosa Counter", "Chinese Wok", "Snack Counter", "Meals Counter"], width=23, font=("Segoe UI", 10))
        station_cb.set(food.get("station", "Main Kitchen"))
        station_cb.grid(row=3, column=1, pady=6)

        def save():
            new_name = name_ent.get().strip()
            new_cat = cat_cb.get().strip()
            new_p = price_ent.get().strip()
            new_station = station_cb.get().strip()

            update_food_item(food_id, new_name, new_cat, new_p, new_station, active_menu)
            self.populate_menu_tree()
            self._update_order_tab_menu()
            dialog.destroy()
            messagebox.showinfo("Updated", f"Food item #{food_id} updated successfully.")

        btn_save = tk.Button(dialog, text="Apply Changes", font=("Segoe UI", 10, "bold"),
                             bg="#2563eb", fg="white", padx=15, pady=6, relief="flat", cursor="hand2", command=save)
        btn_save.pack(pady=(0, 20))

    def _action_delete_menu_item(self):
        sel = self.menu_tree.selection()
        if not sel:
            messagebox.showwarning("Select Item", "Please select a food item to delete.")
            return

        val = self.menu_tree.item(sel[0], "values")
        food_id = int(val[0].replace("#", ""))
        food = find_food_by_id(food_id, active_menu)

        confirm = messagebox.askyesno("Confirm Deletion", f"Are you sure you want to delete '{food['name']}' (#{food_id}) from the menu?")
        if confirm:
            delete_food_item(food_id, active_menu)
            self.populate_menu_tree()
            self._update_order_tab_menu()
            self.refresh_dashboard()
            messagebox.showinfo("Deleted", f"Food item #{food_id} removed.")

    # ==========================================================
    # TAB 3: PLACE ORDER
    # ==========================================================
    def _setup_place_order_tab(self):
        # Two columns: Left = Menu Selection + Cart, Right = Customer Details & Receipt preview
        paned = tk.Frame(self.tab_order, bg="#f8fafc")
        paned.pack(fill="both", expand=True, padx=15, pady=15)

        # Left Column: Menu Picker & Add to Cart
        left_box = tk.LabelFrame(paned, text="🍔 1. Select Food Items",
                                 font=("Segoe UI", 11, "bold"), bg="white", fg="#1e293b", padx=12, pady=12)
        left_box.pack(side="left", fill="both", expand=True, padx=(0, 10))

        # Table of items to select from
        m_cols = ("ID", "Name", "Category", "Price")
        self.order_menu_tree = ttk.Treeview(left_box, columns=m_cols, show="headings", height=8, selectmode="browse")
        self.order_menu_tree.heading("ID", text="ID")
        self.order_menu_tree.heading("Name", text="Food Item")
        self.order_menu_tree.heading("Category", text="Category")
        self.order_menu_tree.heading("Price", text="Price")

        self.order_menu_tree.column("ID", width=55, anchor="center")
        self.order_menu_tree.column("Name", width=190, anchor="w")
        self.order_menu_tree.column("Category", width=100, anchor="center")
        self.order_menu_tree.column("Price", width=80, anchor="center")
        self.order_menu_tree.pack(fill="x", pady=(0, 10))

        # Quantity and Add button row
        qty_bar = tk.Frame(left_box, bg="white")
        qty_bar.pack(fill="x", pady=(0, 12))

        tk.Label(qty_bar, text="Quantity:", font=("Segoe UI", 10, "bold"), bg="white", fg="#1e293b").pack(side="left", padx=(0, 6))
        self.qty_var = tk.IntVar(value=1)
        qty_spin = ttk.Spinbox(qty_bar, from_=1, to=20, textvariable=self.qty_var, width=6, font=("Segoe UI", 10))
        qty_spin.pack(side="left", padx=4)

        btn_add_cart = tk.Button(qty_bar, text="🛒 Add to Cart", font=("Segoe UI", 10, "bold"),
                                 bg="#ea580c", fg="white", padx=12, pady=5, relief="flat", cursor="hand2",
                                 command=self._action_add_to_cart)
        btn_add_cart.pack(side="left", padx=10)

        # Cart Table
        tk.Label(left_box, text="Current Order Cart:", font=("Segoe UI", 10, "bold"), bg="white", fg="#475569").pack(anchor="w", pady=(5, 3))
        c_cols = ("Item", "Qty", "Rate", "Subtotal")
        self.cart_tree = ttk.Treeview(left_box, columns=c_cols, show="headings", height=6)
        self.cart_tree.heading("Item", text="Item Name")
        self.cart_tree.heading("Qty", text="Qty")
        self.cart_tree.heading("Rate", text="Rate")
        self.cart_tree.heading("Subtotal", text="Subtotal")

        self.cart_tree.column("Item", width=200, anchor="w")
        self.cart_tree.column("Qty", width=50, anchor="center")
        self.cart_tree.column("Rate", width=80, anchor="center")
        self.cart_tree.column("Subtotal", width=90, anchor="center")
        self.cart_tree.pack(fill="both", expand=True)

        cart_btn_bar = tk.Frame(left_box, bg="white")
        cart_btn_bar.pack(fill="x", pady=(6, 0))

        btn_remove_cart = tk.Button(cart_btn_bar, text="Remove Selected", font=("Segoe UI", 9),
                                    bg="#f1f5f9", fg="#dc2626", padx=8, pady=3, relief="flat", cursor="hand2",
                                    command=self._action_remove_from_cart)
        btn_remove_cart.pack(side="left")

        btn_clear_cart = tk.Button(cart_btn_bar, text="Clear Cart", font=("Segoe UI", 9),
                                   bg="#f1f5f9", fg="#475569", padx=8, pady=3, relief="flat", cursor="hand2",
                                   command=self._action_clear_cart)
        btn_clear_cart.pack(side="right")

        # Right Column: Customer Details & Order Confirmation
        right_box = tk.LabelFrame(paned, text="📝 2. Customer & Billing Details",
                                  font=("Segoe UI", 11, "bold"), bg="white", fg="#1e293b", padx=15, pady=12, width=380)
        right_box.pack(side="right", fill="both", padx=(10, 0))
        right_box.pack_propagate(False)

        tk.Label(right_box, text="Customer Name *:", font=("Segoe UI", 10, "bold"), bg="white", fg="#1e293b").pack(anchor="w", pady=(4, 2))
        self.cust_name_var = tk.StringVar()
        cust_name_ent = ttk.Entry(right_box, textvariable=self.cust_name_var, font=("Segoe UI", 10))
        cust_name_ent.pack(fill="x", pady=(0, 8))

        tk.Label(right_box, text="Phone / Table / Token:", font=("Segoe UI", 10), bg="white", fg="#1e293b").pack(anchor="w", pady=(4, 2))
        self.cust_phone_var = tk.StringVar()
        cust_phone_ent = ttk.Entry(right_box, textvariable=self.cust_phone_var, font=("Segoe UI", 10))
        cust_phone_ent.pack(fill="x", pady=(0, 8))

        tk.Label(right_box, text="Order Priority (Queue Routing):", font=("Segoe UI", 10, "bold"), bg="white", fg="#1e293b").pack(anchor="w", pady=(4, 2))
        self.priority_var = tk.IntVar(value=3)
        pri_combo = ttk.Combobox(right_box, values=["1 - VIP / Urgent Catering", "2 - Express / Takeaway", "3 - Normal Dining (Standard)"],
                                 state="readonly", font=("Segoe UI", 10))
        pri_combo.current(2)
        pri_combo.pack(fill="x", pady=(0, 15))
        self.pri_combo = pri_combo

        # Bill calculation breakdown card
        bill_card = tk.Frame(right_box, bg="#f8fafc", relief="ridge", bd=1, padx=12, pady=10)
        bill_card.pack(fill="x", pady=(0, 15))

        self.bill_subtotal_lbl = tk.Label(bill_card, text="Subtotal: Rs. 0.00", font=("Segoe UI", 10), bg="#f8fafc", fg="#475569")
        self.bill_subtotal_lbl.pack(anchor="w")

        self.bill_tax_lbl = tk.Label(bill_card, text="GST (5%): Rs. 0.00", font=("Segoe UI", 10), bg="#f8fafc", fg="#475569")
        self.bill_tax_lbl.pack(anchor="w")

        self.bill_total_lbl = tk.Label(bill_card, text="Total Payable: Rs. 0.00", font=("Segoe UI", 12, "bold"), bg="#f8fafc", fg="#16a34a")
        self.bill_total_lbl.pack(anchor="w", pady=(4, 0))

        # Confirm Order Button
        btn_confirm = tk.Button(right_box, text="✅ Confirm & Place Order", font=("Segoe UI", 12, "bold"),
                                bg="#16a34a", fg="white", pady=10, relief="flat", cursor="hand2",
                                command=self._action_confirm_place_order)
        btn_confirm.pack(fill="x", pady=(5, 10))

        self._update_order_tab_menu()

    def _update_order_tab_menu(self):
        """Populate items into the order creation treeview."""
        for item in self.order_menu_tree.get_children():
            self.order_menu_tree.delete(item)
        for food in active_menu:
            self.order_menu_tree.insert("", "end", values=(
                f"#{food.get('food_id')}",
                food.get('name'),
                food.get('category'),
                f"Rs. {food.get('price', 0.0):.2f}"
            ))

    def _action_add_to_cart(self):
        sel = self.order_menu_tree.selection()
        if not sel:
            messagebox.showwarning("Select Item", "Please select a food item to add to the cart.")
            return

        val = self.order_menu_tree.item(sel[0], "values")
        food_id = int(val[0].replace("#", ""))
        food = find_food_by_id(food_id, active_menu)

        qty = self.qty_var.get()
        if qty <= 0:
            messagebox.showwarning("Invalid Quantity", "Quantity must be at least 1.")
            return

        # Check if already in cart
        for itm in self.cart_items:
            if itm["food_id"] == food_id:
                itm["quantity"] += qty
                itm["subtotal"] = round(itm["quantity"] * itm["price"], 2)
                self._refresh_cart_view()
                return

        subtotal = round(qty * food["price"], 2)
        self.cart_items.append({
            "food_id": food_id,
            "name": food["name"],
            "quantity": qty,
            "price": food["price"],
            "subtotal": subtotal
        })
        self._refresh_cart_view()

    def _action_remove_from_cart(self):
        sel = self.cart_tree.selection()
        if not sel:
            return
        idx = self.cart_tree.index(sel[0])
        del self.cart_items[idx]
        self._refresh_cart_view()

    def _action_clear_cart(self):
        self.cart_items.clear()
        self._refresh_cart_view()

    def _refresh_cart_view(self):
        for item in self.cart_tree.get_children():
            self.cart_tree.delete(item)
        subtotal = 0.0
        for itm in self.cart_items:
            subtotal += itm["subtotal"]
            self.cart_tree.insert("", "end", values=(
                itm["name"],
                itm["quantity"],
                f"Rs. {itm['price']:.2f}",
                f"Rs. {itm['subtotal']:.2f}"
            ))
        tax = round(subtotal * 0.05, 2)
        total = round(subtotal + tax, 2)
        self.bill_subtotal_lbl.config(text=f"Subtotal: Rs. {subtotal:.2f}")
        self.bill_tax_lbl.config(text=f"GST (5%): Rs. {tax:.2f}")
        self.bill_total_lbl.config(text=f"Total Payable: Rs. {total:.2f}")

    def _action_confirm_place_order(self):
        cust_name = self.cust_name_var.get().strip()
        if not cust_name:
            messagebox.showerror("Customer Name Required", "Please enter the customer name before placing order.")
            return

        if not self.cart_items:
            messagebox.showwarning("Cart Empty", "Please add at least one food item to the order cart.")
            return

        phone = self.cust_phone_var.get().strip() or "N/A"

        # Determine priority
        p_text = self.pri_combo.get()
        if "1 - VIP" in p_text:
            pri = 1
        elif "2 - Express" in p_text:
            pri = 2
        else:
            pri = 3

        new_order = create_order(cust_name, phone, self.cart_items, priority=pri, orders_list=active_orders_list)
        if new_order:
            # Sync structures
            order_linked_list.add_order(new_order)
            kitchen_fifo_queue.enqueue(new_order)
            vip_priority_queue.enqueue(new_order, pri)
            order_bst.insert(new_order["order_id"], new_order)
            undo_action_stack.push({
                "action_type": "PLACE_ORDER",
                "order_id": new_order["order_id"],
                "description": f"Placed order for {cust_name}",
                "order_ref": new_order
            })

            # Clear inputs
            self.cart_items.clear()
            self._refresh_cart_view()
            self.cust_name_var.set("")
            self.cust_phone_var.set("")

            self.refresh_dashboard()
            self.refresh_manage_tab()
            self.refresh_sales_report_tab()

            messagebox.showinfo("Order Placed Successfully! 🎉",
                                f"Order #{new_order['order_id']} placed for {cust_name}!\n"
                                f"Total Amount: Rs. {new_order['total_amount']:.2f}\n"
                                f"Status: Added to Linked List & Kitchen Queue.")

    # ==========================================================
    # TAB 4: MANAGE ORDERS
    # ==========================================================
    def _setup_manage_orders_tab(self):
        # Action Toolbar
        toolbar = tk.Frame(self.tab_manage, bg="white", padx=15, pady=10, relief="ridge", bd=1)
        toolbar.pack(fill="x", padx=15, pady=12)

        btn_proc_fifo = tk.Button(toolbar, text="🍳 Process Next FIFO Order", font=("Segoe UI", 10, "bold"),
                                  bg="#2563eb", fg="white", padx=10, pady=5, relief="flat", cursor="hand2",
                                  command=self._action_process_next_fifo)
        btn_proc_fifo.pack(side="left", padx=5)

        btn_proc_vip = tk.Button(toolbar, text="⭐ Process Next VIP Order", font=("Segoe UI", 10, "bold"),
                                 bg="#d97706", fg="white", padx=10, pady=5, relief="flat", cursor="hand2",
                                 command=self._action_process_next_vip)
        btn_proc_vip.pack(side="left", padx=5)

        btn_undo = tk.Button(toolbar, text="↩️ Undo Last Action", font=("Segoe UI", 10, "bold"),
                             bg="#475569", fg="white", padx=10, pady=5, relief="flat", cursor="hand2",
                             command=self._action_undo_stack)
        btn_undo.pack(side="left", padx=5)

        btn_cancel = tk.Button(toolbar, text="❌ Cancel Selected Order", font=("Segoe UI", 10),
                               bg="#fee2e2", fg="#dc2626", padx=10, pady=5, relief="flat", cursor="hand2",
                               command=self._action_cancel_selected_order)
        btn_cancel.pack(side="right", padx=5)

        # Panes
        paned = tk.Frame(self.tab_manage, bg="#f8fafc")
        paned.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        # Left: Active Orders (Linked List representation)
        left_box = tk.LabelFrame(paned, text="🔗 Active Orders (Singly Linked List Chain)",
                                 font=("Segoe UI", 11, "bold"), bg="white", fg="#1e293b", padx=10, pady=10)
        left_box.pack(side="left", fill="both", expand=True, padx=(0, 8))

        o_cols = ("Order ID", "Customer", "Phone", "Total", "Status", "Priority")
        self.manage_orders_tree = ttk.Treeview(left_box, columns=o_cols, show="headings", height=14)
        for c in o_cols:
            self.manage_orders_tree.heading(c, text=c)
            self.manage_orders_tree.column(c, width=80, anchor="center")
        self.manage_orders_tree.column("Customer", width=130, anchor="w")
        self.manage_orders_tree.pack(fill="both", expand=True)

        # Right: Split into Kitchen FIFO Queue & VIP Priority Queue
        right_box = tk.Frame(paned, bg="#f8fafc")
        right_box.pack(side="right", fill="both", expand=True, padx=(8, 0))

        # Kitchen FIFO
        fifo_box = tk.LabelFrame(right_box, text="⏳ Kitchen Queue (FIFO Order Processing)",
                                 font=("Segoe UI", 10, "bold"), bg="white", fg="#1e293b", padx=8, pady=8)
        fifo_box.pack(fill="both", expand=True, pady=(0, 8))

        q_cols = ("Seq", "Order ID", "Customer", "Items", "Status")
        self.manage_fifo_tree = ttk.Treeview(fifo_box, columns=q_cols, show="headings", height=6)
        for c in q_cols:
            self.manage_fifo_tree.heading(c, text=c)
            self.manage_fifo_tree.column(c, width=70, anchor="center")
        self.manage_fifo_tree.column("Customer", width=120, anchor="w")
        self.manage_fifo_tree.pack(fill="both", expand=True)

        # VIP Priority Queue
        pri_box = tk.LabelFrame(right_box, text="⭐ Priority Queue (VIP / Express Orders First)",
                                font=("Segoe UI", 10, "bold"), bg="white", fg="#1e293b", padx=8, pady=8)
        pri_box.pack(fill="both", expand=True)

        p_cols = ("Rank", "Order ID", "Customer", "Priority")
        self.manage_priority_tree = ttk.Treeview(pri_box, columns=p_cols, show="headings", height=6)
        for c in p_cols:
            self.manage_priority_tree.heading(c, text=c)
            self.manage_priority_tree.column(c, width=75, anchor="center")
        self.manage_priority_tree.column("Customer", width=130, anchor="w")
        self.manage_priority_tree.pack(fill="both", expand=True)

        self.refresh_manage_tab()

    def refresh_manage_tab(self):
        # Linked List active orders
        for item in self.manage_orders_tree.get_children():
            self.manage_orders_tree.delete(item)
        orders_from_ll = order_linked_list.get_all_orders()
        for o in orders_from_ll:
            pri_str = {1: "1-VIP", 2: "2-Express", 3: "3-Normal"}.get(o.get("priority", 3), "Normal")
            self.manage_orders_tree.insert("", "end", values=(
                f"#{o.get('order_id')}",
                o.get('customer_name'),
                o.get('phone', 'N/A'),
                f"Rs. {o.get('total_amount', 0.0):.2f}",
                o.get('status', 'Pending'),
                pri_str
            ))

        # FIFO Queue
        for item in self.manage_fifo_tree.get_children():
            self.manage_fifo_tree.delete(item)
        for idx, o in enumerate(kitchen_fifo_queue.queue, 1):
            self.manage_fifo_tree.insert("", "end", values=(
                f"#{idx}",
                f"#{o.get('order_id')}",
                o.get('customer_name'),
                f"{len(o.get('items', []))} items",
                o.get('status', 'Pending')
            ))

        # Priority Queue
        for item in self.manage_priority_tree.get_children():
            self.manage_priority_tree.delete(item)
        sorted_pq = sorted(vip_priority_queue.queue, key=lambda itm: itm["priority"])
        for idx, itm in enumerate(sorted_pq, 1):
            o = itm["order"]
            p = itm["priority"]
            p_label = {1: "VIP / Urgent", 2: "Express", 3: "Normal"}.get(p, f"Rank {p}")
            self.manage_priority_tree.insert("", "end", values=(
                f"#{idx}",
                f"#{o.get('order_id')}",
                o.get('customer_name'),
                p_label
            ))

    def _action_process_next_fifo(self):
        served = kitchen_fifo_queue.dequeue()
        if served:
            served["status"] = "Completed"
            order_linked_list.update_status(served["order_id"], "Completed")

            # Remove from priority queue if present
            vip_priority_queue.queue = [item for item in vip_priority_queue.queue if item["order"]["order_id"] != served["order_id"]]

            undo_action_stack.push({
                "action_type": "PROCESS_ORDER",
                "order_id": served["order_id"],
                "description": f"Processed order #{served['order_id']}",
                "order_ref": served
            })

            self.refresh_dashboard()
            self.refresh_manage_tab()
            self.refresh_sales_report_tab()
            messagebox.showinfo("Order Prepared", f"Kitchen finished preparation for Order #{served['order_id']} ({served['customer_name']}). Marked as Completed!")
        else:
            messagebox.showinfo("Queue Empty", "No orders currently waiting in the kitchen FIFO queue.")

    def _action_process_next_vip(self):
        served = vip_priority_queue.dequeue()
        if served:
            served["status"] = "Completed"
            order_linked_list.update_status(served["order_id"], "Completed")

            # Remove from fifo queue if present
            kitchen_fifo_queue.queue = [o for o in kitchen_fifo_queue.queue if o["order_id"] != served["order_id"]]

            undo_action_stack.push({
                "action_type": "PROCESS_ORDER",
                "order_id": served["order_id"],
                "description": f"Processed VIP order #{served['order_id']}",
                "order_ref": served
            })

            self.refresh_dashboard()
            self.refresh_manage_tab()
            self.refresh_sales_report_tab()
            messagebox.showinfo("VIP Order Dispatched", f"Priority Order #{served['order_id']} ({served['customer_name']}) dispatched with urgency!")
        else:
            messagebox.showinfo("Priority Queue Empty", "No priority orders waiting in the queue.")

    def _action_cancel_selected_order(self):
        sel = self.manage_orders_tree.selection()
        if not sel:
            messagebox.showwarning("Select Order", "Please select an order from the list to cancel.")
            return

        val = self.manage_orders_tree.item(sel[0], "values")
        order_id = int(val[0].replace("#", ""))
        order = linear_search_order_by_id(active_orders_list, order_id)

        confirm = messagebox.askyesno("Confirm Cancellation", f"Are you sure you want to cancel and remove Order #{order_id}?")
        if confirm and order:
            order_linked_list.delete_order(order_id)
            if order in active_orders_list:
                active_orders_list.remove(order)
            kitchen_fifo_queue.queue = [o for o in kitchen_fifo_queue.queue if o["order_id"] != order_id]
            vip_priority_queue.queue = [itm for itm in vip_priority_queue.queue if itm["order"]["order_id"] != order_id]

            undo_action_stack.push({
                "action_type": "CANCEL_ORDER",
                "order_id": order_id,
                "description": f"Cancelled order #{order_id}",
                "order_ref": order
            })

            self.refresh_dashboard()
            self.refresh_manage_tab()
            self.refresh_sales_report_tab()
            messagebox.showinfo("Order Cancelled", f"Order #{order_id} has been cancelled and removed from active records.")

    def _action_undo_stack(self):
        action = undo_action_stack.pop()
        if not action:
            messagebox.showinfo("Undo Stack", "Action Stack is empty. Nothing to undo.")
            return

        act_type = action.get("action_type")
        oid = action.get("order_id")
        order_ref = action.get("order_ref")

        if act_type == "PLACE_ORDER":
            order_linked_list.delete_order(oid)
            if order_ref in active_orders_list:
                active_orders_list.remove(order_ref)
            kitchen_fifo_queue.queue = [o for o in kitchen_fifo_queue.queue if o["order_id"] != oid]
            vip_priority_queue.queue = [itm for itm in vip_priority_queue.queue if itm["order"]["order_id"] != oid]
            messagebox.showinfo("Undo Completed", f"Undid Order #{oid} placement. Order removed from system.")

        elif act_type == "PROCESS_ORDER":
            if order_ref:
                order_ref["status"] = "Pending"
                order_linked_list.update_status(oid, "Pending")
                kitchen_fifo_queue.enqueue(order_ref)
                vip_priority_queue.enqueue(order_ref, order_ref.get("priority", 3))
            messagebox.showinfo("Undo Completed", f"Undid completion of Order #{oid}. Order returned to Kitchen Queue as Pending.")

        elif act_type == "CANCEL_ORDER":
            if order_ref:
                active_orders_list.append(order_ref)
                order_linked_list.add_order(order_ref)
                if order_ref.get("status") in ("Pending", "Preparing"):
                    kitchen_fifo_queue.enqueue(order_ref)
                    vip_priority_queue.enqueue(order_ref, order_ref.get("priority", 3))
            messagebox.showinfo("Undo Completed", f"Undid cancellation. Order #{oid} restored.")

        elif act_type == "ADD_MENU_ITEM":
            itm = action.get("item_ref")
            if itm in active_menu:
                active_menu.remove(itm)
            self.populate_menu_tree()
            self._update_order_tab_menu()
            messagebox.showinfo("Undo Completed", f"Undid adding menu item '{itm.get('name')}'.")

        self.refresh_dashboard()
        self.refresh_manage_tab()
        self.refresh_sales_report_tab()

    # ==========================================================
    # TAB 5: SEARCH ORDERS (BST vs Linear Search)
    # ==========================================================
    def _setup_search_orders_tab(self):
        top_bar = tk.Frame(self.tab_search, bg="white", padx=15, pady=15, relief="ridge", bd=1)
        top_bar.pack(fill="x", padx=15, pady=15)

        tk.Label(top_bar, text="Search Order by Order ID:", font=("Segoe UI", 11, "bold"), bg="white", fg="#1e293b").pack(side="left", padx=(0, 8))
        self.search_order_var = tk.StringVar()
        s_ent = ttk.Entry(top_bar, textvariable=self.search_order_var, font=("Segoe UI", 11), width=15)
        s_ent.pack(side="left", padx=5)

        self.search_algo_var = tk.StringVar(value="BST")
        tk.Radiobutton(top_bar, text="🌳 Binary Search Tree (O(log n))", variable=self.search_algo_var,
                       value="BST", font=("Segoe UI", 10, "bold"), bg="white", fg="#0284c7").pack(side="left", padx=12)
        tk.Radiobutton(top_bar, text="🔍 Linear Search (O(n))", variable=self.search_algo_var,
                       value="Linear", font=("Segoe UI", 10), bg="white", fg="#475569").pack(side="left", padx=5)

        btn_run_search = tk.Button(top_bar, text="Find Order", font=("Segoe UI", 10, "bold"),
                                   bg="#0284c7", fg="white", padx=14, pady=5, relief="flat", cursor="hand2",
                                   command=self._action_run_order_search)
        btn_run_search.pack(side="left", padx=15)

        # Content Split: Left = Step-by-step Academic Analysis, Right = Formatted Receipt Card
        content = tk.Frame(self.tab_search, bg="#f8fafc")
        content.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        # Left: Algorithm Analysis Panel
        left_analysis = tk.LabelFrame(content, text="🔬 Data Structure Search Path & Complexity Analysis",
                                      font=("Segoe UI", 11, "bold"), bg="white", fg="#1e293b", padx=15, pady=15)
        left_analysis.pack(side="left", fill="both", expand=True, padx=(0, 10))

        self.analysis_text = tk.Text(left_analysis, font=("Consolas", 10), bg="#f8fafc", fg="#0f172a",
                                     relief="flat", padx=10, pady=10)
        self.analysis_text.pack(fill="both", expand=True)

        # Right: Order Details Receipt Card
        right_receipt = tk.LabelFrame(content, text="🧾 Order Receipt Details",
                                      font=("Segoe UI", 11, "bold"), bg="white", fg="#1e293b", padx=15, pady=15, width=420)
        right_receipt.pack(side="right", fill="both", padx=(10, 0))
        right_receipt.pack_propagate(False)

        self.receipt_text = tk.Text(right_receipt, font=("Consolas", 10), bg="#ffffff", fg="#0f172a",
                                    relief="solid", bd=1, padx=12, pady=12)
        self.receipt_text.pack(fill="both", expand=True)

        self._show_default_search_prompt()

    def _show_default_search_prompt(self):
        self.analysis_text.delete("1.0", "end")
        self.analysis_text.insert("end",
            "=================================================================\n"
            "         ORDER SEARCH COMPARISON: BST vs LINEAR SEARCH           \n"
            "=================================================================\n\n"
            "Enter an Order ID above (e.g. 501, 502, 503, 504) and click Find.\n\n"
            "ALGORITHM COMPARISON:\n"
            "1. Binary Search Tree (BST):\n"
            "   - Organizes keys hierarchically.\n"
            "   - Average Time Complexity: O(log n)\n"
            "   - Each comparison cuts search space in half (left if <, right if >).\n\n"
            "2. Linear Search:\n"
            "   - Sequentially checks each order node from index 0.\n"
            "   - Time Complexity: O(n)\n"
            "   - Best for small or completely unsorted collections.\n\n"
            "Current BST Indexed Keys:\n"
            f"-> {order_bst.get_inorder_list()}\n"
        )

        self.receipt_text.delete("1.0", "end")
        self.receipt_text.insert("end", "\nNo order selected.\nReceipt will appear here.")

    def _action_run_order_search(self):
        query = self.search_order_var.get().strip()
        if not query or not query.isdigit():
            messagebox.showwarning("Invalid Input", "Please enter a valid numeric Order ID (e.g. 501).")
            return

        order_id = int(query)
        algo = self.search_algo_var.get()

        self.analysis_text.delete("1.0", "end")
        self.receipt_text.delete("1.0", "end")

        if algo == "BST":
            # Search using BST
            node, comparisons, path = order_bst.search_with_path(order_id)
            path_str = " -> ".join([f"Node({p})" for p in path]) if path else "None"

            self.analysis_text.insert("end",
                "============================================================\n"
                "           BINARY SEARCH TREE (BST) LOOKUP RESULTS          \n"
                "============================================================\n\n"
                f"Target Order ID       : #{order_id}\n"
                f"Lookup Status         : {'FOUND' if node else 'NOT FOUND'}\n"
                f"Comparisons Performed : {comparisons}\n"
                f"Traversal Path Taken  : {path_str}\n"
                f"Theoretical Cost      : O(log n) average, O(n) worst case\n"
                f"BST Node Height       : 3 levels\n\n"
                "EXPLANATION:\n"
                "The search begins at the BST root. At each step, the search key is\n"
                "compared with current node's order_id. If target < current, it branches\n"
                "left; if target > current, it branches right. This eliminates half\n"
                "of remaining candidates per level.\n"
            )

            if node and node.order_data:
                self._format_receipt(node.order_data)
            else:
                self.receipt_text.insert("end", f"\nOrder #{order_id} was not found in the BST index.")
        else:
            # Linear Search
            steps = 0
            found_order = None
            for o in active_orders_list:
                steps += 1
                if o.get("order_id") == order_id:
                    found_order = o
                    break

            self.analysis_text.insert("end",
                "============================================================\n"
                "             LINEAR SEARCH LOOKUP RESULTS                   \n"
                "============================================================\n\n"
                f"Target Order ID       : #{order_id}\n"
                f"Lookup Status         : {'FOUND' if found_order else 'NOT FOUND'}\n"
                f"Comparisons Performed : {steps} / {len(active_orders_list)}\n"
                f"Theoretical Cost      : O(1) best, O(n) worst\n\n"
                "EXPLANATION:\n"
                "Linear search examines each record sequentially from index 0 until\n"
                "matching order_id is found or end of list is reached.\n"
            )

            if found_order:
                self._format_receipt(found_order)
            else:
                self.receipt_text.insert("end", f"\nOrder #{order_id} was not found in active records.")

    def _format_receipt(self, order):
        pri_map = {1: "VIP / Urgent", 2: "Express", 3: "Normal Dining"}
        txt = (
            "=========================================\n"
            "        FOOD COURT ORDER RECEIPT         \n"
            "=========================================\n"
            f" Order ID   : #{order.get('order_id')}\n"
            f" Customer   : {order.get('customer_name')}\n"
            f" Contact    : {order.get('phone', 'N/A')}\n"
            f" Order Time : {order.get('order_time', 'N/A')}\n"
            f" Priority   : {pri_map.get(order.get('priority', 3))}\n"
            f" Status     : {order.get('status', 'Pending')}\n"
            "-----------------------------------------\n"
            f"{'Item':<22}{'Qty':<5}{'Price':<7}{'Subtotal'}\n"
            "-----------------------------------------\n"
        )
        for itm in order.get("items", []):
            txt += f"{itm['name'][:20]:<22}{itm['quantity']:<5}{itm['price']:<7.0f}Rs.{itm['subtotal']:.2f}\n"
        txt += (
            "-----------------------------------------\n"
            f" TOTAL BILL: Rs. {order.get('total_amount', 0.0):.2f}\n"
            "=========================================\n"
            "     Thank you for dining with us!       \n"
            "=========================================\n"
        )
        self.receipt_text.insert("end", txt)

    # ==========================================================
    # TAB 6: FOOD COUNTER NETWORK (GRAPH BFS / DFS)
    # ==========================================================
    def _setup_counter_network_tab(self):
        # Top toolbar
        toolbar = tk.Frame(self.tab_network, bg="white", padx=15, pady=12, relief="ridge", bd=1)
        toolbar.pack(fill="x", padx=15, pady=15)

        tk.Label(toolbar, text="Starting Counter / Station:", font=("Segoe UI", 10, "bold"), bg="white", fg="#1e293b").pack(side="left", padx=(0, 8))
        self.graph_start_cb = ttk.Combobox(toolbar, values=list(counter_graph.graph.keys()),
                                           width=22, state="readonly", font=("Segoe UI", 10))
        self.graph_start_cb.set("Billing Desk")
        self.graph_start_cb.pack(side="left", padx=5)

        btn_bfs = tk.Button(toolbar, text="🌊 Run BFS Traversal (Breadth-First)", font=("Segoe UI", 10, "bold"),
                            bg="#0284c7", fg="white", padx=12, pady=5, relief="flat", cursor="hand2",
                            command=self._action_run_bfs)
        btn_bfs.pack(side="left", padx=10)

        btn_dfs = tk.Button(toolbar, text="🌲 Run DFS Traversal (Depth-First)", font=("Segoe UI", 10, "bold"),
                            bg="#7c3aed", fg="white", padx=12, pady=5, relief="flat", cursor="hand2",
                            command=self._action_run_dfs)
        btn_dfs.pack(side="left", padx=5)

        # Main Split
        content = tk.Frame(self.tab_network, bg="#f8fafc")
        content.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        # Left: Interactive Map Canvas
        canvas_box = tk.LabelFrame(content, text="🗺️ Food Court Physical Layout & Station Connections",
                                   font=("Segoe UI", 11, "bold"), bg="white", fg="#1e293b", padx=10, pady=10)
        canvas_box.pack(side="left", fill="both", expand=True, padx=(0, 10))

        self.graph_canvas = tk.Canvas(canvas_box, bg="#f8fafc", highlightthickness=0)
        self.graph_canvas.pack(fill="both", expand=True)

        # Right: Traversal log & Adjacency list
        right_log = tk.LabelFrame(content, text="📋 Routing & Adjacency Details",
                                  font=("Segoe UI", 11, "bold"), bg="white", fg="#1e293b", padx=12, pady=12, width=380)
        right_log.pack(side="right", fill="both", padx=(10, 0))
        right_log.pack_propagate(False)

        self.graph_log_text = tk.Text(right_log, font=("Consolas", 10), bg="#ffffff", fg="#0f172a",
                                      relief="solid", bd=1, padx=10, pady=10)
        self.graph_log_text.pack(fill="both", expand=True)

        self.node_coords = {
            "Billing Desk": (110, 240),
            "Beverage Counter": (270, 90),
            "Burger Station": (270, 240),
            "Snack Counter": (270, 390),
            "Pizza Station": (440, 160),
            "Dosa Counter": (440, 320),
            "Chinese Wok": (590, 160),
            "Meals Counter": (590, 320),
            "Pickup & Delivery Counter": (730, 240)
        }

        self._draw_graph_network()

    def _draw_graph_network(self, highlighted_nodes=None):
        self.graph_canvas.delete("all")
        if highlighted_nodes is None:
            highlighted_nodes = []

        # Draw edges
        for node, neighbors in counter_graph.graph.items():
            if node in self.node_coords:
                x1, y1 = self.node_coords[node]
                for nbr in neighbors:
                    if nbr in self.node_coords:
                        x2, y2 = self.node_coords[nbr]
                        self.graph_canvas.create_line(x1, y1, x2, y2, fill="#cbd5e1", width=2)

        # Draw nodes
        r = 24
        for name, (x, y) in self.node_coords.items():
            if name in highlighted_nodes:
                idx = highlighted_nodes.index(name) + 1
                color = "#ea580c"
                text_color = "white"
                tag_label = f"#{idx}"
            else:
                color = "#3b82f6"
                text_color = "white"
                tag_label = ""

            self.graph_canvas.create_oval(x - r, y - r, x + r, y + r, fill=color, outline="#1e293b", width=2)
            if tag_label:
                self.graph_canvas.create_text(x, y - 3, text=tag_label, font=("Segoe UI", 10, "bold"), fill="white")
                self.graph_canvas.create_text(x, y + 34, text=name, font=("Segoe UI", 8, "bold"), fill="#0f172a")
            else:
                self.graph_canvas.create_text(x, y + 32, text=name, font=("Segoe UI", 8, "bold"), fill="#475569")

        # Initial adjacency list display
        self.graph_log_text.delete("1.0", "end")
        self.graph_log_text.insert("end",
            "=========================================\n"
            "       CANTEEN GRAPH ADJACENCY LIST      \n"
            "=========================================\n"
        )
        for counter, conns in counter_graph.graph.items():
            conns_str = ", ".join(conns)
            self.graph_log_text.insert("end", f"[{counter}]\n -> {conns_str}\n\n")

    def _action_run_bfs(self):
        start = self.graph_start_cb.get()
        order = counter_graph.get_bfs_order(start)
        self._draw_graph_network(order)

        self.graph_log_text.delete("1.0", "end")
        self.graph_log_text.insert("end",
            "=========================================\n"
            "   BREADTH-FIRST SEARCH (BFS) TRAVERSAL  \n"
            "=========================================\n\n"
            f"Starting Station: {start}\n\n"
            "Traversal Order (Queue-based):\n"
        )
        for idx, node in enumerate(order, 1):
            self.graph_log_text.insert("end", f" Step {idx}: {node}\n")

        self.graph_log_text.insert("end",
            "\nFull Route:\n" + " -> ".join(order) + "\n\n"
            "BFS explores all direct neighbor counters\n"
            "layer-by-layer using a FIFO Queue before\n"
            "proceeding deeper into the transit network.\n"
        )

    def _action_run_dfs(self):
        start = self.graph_start_cb.get()
        order = counter_graph.get_dfs_order(start)
        self._draw_graph_network(order)

        self.graph_log_text.delete("1.0", "end")
        self.graph_log_text.insert("end",
            "=========================================\n"
            "    DEPTH-FIRST SEARCH (DFS) TRAVERSAL   \n"
            "=========================================\n\n"
            f"Starting Station: {start}\n\n"
            "Traversal Order (Recursion / Stack):\n"
        )
        for idx, node in enumerate(order, 1):
            self.graph_log_text.insert("end", f" Step {idx}: {node}\n")

        self.graph_log_text.insert("end",
            "\nFull Route:\n" + " -> ".join(order) + "\n\n"
            "DFS explores as far along each station\n"
            "branch as possible before backtracking,\n"
            "mimicking slip delivery along a linear trail.\n"
        )

    # ==========================================================
    # TAB 7: SALES REPORT
    # ==========================================================
    def _setup_sales_report_tab(self):
        top_cards = tk.Frame(self.tab_report, bg="#f8fafc")
        top_cards.pack(fill="x", padx=15, pady=15)

        self.rep_orders_lbl = self._create_kpi_card(top_cards, "Orders Completed", "0", "#2563eb", 0)
        self.rep_revenue_lbl = self._create_kpi_card(top_cards, "Gross Revenue", "Rs. 0.00", "#16a34a", 1)
        self.rep_aov_lbl = self._create_kpi_card(top_cards, "Average Order Value", "Rs. 0.00", "#ea580c", 2)
        self.rep_items_sold_lbl = self._create_kpi_card(top_cards, "Items Sold", "0 units", "#9333ea", 3)

        # Toolbar
        toolbar = tk.Frame(self.tab_report, bg="white", padx=15, pady=10, relief="ridge", bd=1)
        toolbar.pack(fill="x", padx=15, pady=(0, 15))

        tk.Label(toolbar, text="Sort Orders (Insertion Sort):", font=("Segoe UI", 10, "bold"), bg="white", fg="#1e293b").pack(side="left", padx=(0, 8))

        btn_sort_amt_desc = tk.Button(toolbar, text="Amount: High → Low", font=("Segoe UI", 9, "bold"),
                                      bg="#0284c7", fg="white", padx=10, pady=4, relief="flat", cursor="hand2",
                                      command=lambda: self._sort_report_insertion(False))
        btn_sort_amt_desc.pack(side="left", padx=4)

        btn_sort_amt_asc = tk.Button(toolbar, text="Amount: Low → High", font=("Segoe UI", 9),
                                     bg="#f1f5f9", fg="#0f172a", padx=10, pady=4, relief="flat", cursor="hand2",
                                     command=lambda: self._sort_report_insertion(True))
        btn_sort_amt_asc.pack(side="left", padx=4)

        btn_refresh_rep = tk.Button(toolbar, text="🔄 Refresh Report", font=("Segoe UI", 9),
                                    bg="#e2e8f0", fg="#1e293b", padx=10, pady=4, relief="flat", cursor="hand2",
                                    command=self.refresh_sales_report_tab)
        btn_refresh_rep.pack(side="right", padx=4)

        # Table
        t_frame = tk.Frame(self.tab_report, bg="white", relief="ridge", bd=1)
        t_frame.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        r_cols = ("Order ID", "Customer", "Phone", "Time", "Items Ordered", "Total Bill", "Status")
        self.sales_tree = ttk.Treeview(t_frame, columns=r_cols, show="headings", height=12)
        for c in r_cols:
            self.sales_tree.heading(c, text=c)
            self.sales_tree.column(c, width=100, anchor="center")
        self.sales_tree.column("Customer", width=140, anchor="w")
        self.sales_tree.column("Items Ordered", width=220, anchor="w")
        self.sales_tree.pack(fill="both", expand=True)

        self.refresh_sales_report_tab()

    def refresh_sales_report_tab(self, orders_to_display=None):
        if orders_to_display is None:
            orders_to_display = active_orders_list

        total_orders = len(active_orders_list)
        total_rev = sum(o.get("total_amount", 0.0) for o in active_orders_list)
        aov = (total_rev / total_orders) if total_orders > 0 else 0.0
        total_items_sold = sum(
            sum(itm.get("quantity", 1) for itm in o.get("items", []))
            for o in active_orders_list
        )

        self.rep_orders_lbl.config(text=str(total_orders))
        self.rep_revenue_lbl.config(text=f"Rs. {total_rev:.2f}")
        self.rep_aov_lbl.config(text=f"Rs. {aov:.2f}")
        self.rep_items_sold_lbl.config(text=f"{total_items_sold} items")

        for item in self.sales_tree.get_children():
            self.sales_tree.delete(item)

        for o in orders_to_display:
            items_summary = ", ".join([f"{itm['name']} x{itm['quantity']}" for itm in o.get("items", [])])
            self.sales_tree.insert("", "end", values=(
                f"#{o.get('order_id')}",
                o.get('customer_name'),
                o.get('phone', 'N/A'),
                o.get('order_time', 'N/A'),
                items_summary,
                f"Rs. {o.get('total_amount', 0.0):.2f}",
                o.get('status', 'Pending')
            ))

    def _sort_report_insertion(self, ascending=True):
        sorted_orders = insertion_sort_orders_by_amount(active_orders_list, ascending=ascending)
        self.refresh_sales_report_tab(sorted_orders)
        order_str = "Lowest to Highest" if ascending else "Highest to Lowest"
        messagebox.showinfo("Insertion Sort", f"Orders successfully sorted by Total Bill Amount ({order_str}) using Insertion Sort.")


# ==========================================================
# MAIN ENTRY POINT
# ==========================================================

def run_app():
    root = tk.Tk()
    app = CanteenApp(root)
    root.mainloop()


if __name__ == "__main__":
    run_app()
