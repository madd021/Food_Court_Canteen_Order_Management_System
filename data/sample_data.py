"""
Sample data for Food Court / Canteen Order Management System.
Contains initial food menu items and sample customer orders.
"""

# Master food menu items
menu_items = [
    {
        "food_id": 101,
        "name": "Veg Cheese Burger",
        "category": "Fast Food",
        "price": 80.0,
        "station": "Burger Station"
    },
    {
        "food_id": 102,
        "name": "Paneer Tikka Pizza",
        "category": "Fast Food",
        "price": 180.0,
        "station": "Pizza Station"
    },
    {
        "food_id": 103,
        "name": "Cold Coffee with Ice Cream",
        "category": "Beverages",
        "price": 65.0,
        "station": "Beverage Counter"
    },
    {
        "food_id": 104,
        "name": "Mysore Masala Dosa",
        "category": "South Indian",
        "price": 95.0,
        "station": "Dosa Counter"
    },
    {
        "food_id": 105,
        "name": "Veg Hakka Noodles",
        "category": "Chinese",
        "price": 120.0,
        "station": "Chinese Wok"
    },
    {
        "food_id": 106,
        "name": "Peri Peri French Fries",
        "category": "Snacks",
        "price": 70.0,
        "station": "Snack Counter"
    },
    {
        "food_id": 107,
        "name": "Mango Smoothie",
        "category": "Beverages",
        "price": 85.0,
        "station": "Beverage Counter"
    },
    {
        "food_id": 108,
        "name": "Special Veg Biryani",
        "category": "Meals",
        "price": 150.0,
        "station": "Meals Counter"
    }
]

# Initial sample customer orders
initial_orders = [
    {
        "order_id": 501,
        "customer_name": "Madhav Patel",
        "phone": "9876543210",
        "items": [
            {"food_id": 101, "name": "Veg Cheese Burger", "quantity": 2, "price": 80.0, "subtotal": 160.0},
            {"food_id": 103, "name": "Cold Coffee with Ice Cream", "quantity": 1, "price": 65.0, "subtotal": 65.0}
        ],
        "total_amount": 225.0,
        "status": "Completed",
        "priority": 3,
        "order_time": "12:15 PM"
    },
    {
        "order_id": 502,
        "customer_name": "Aarav Sharma",
        "phone": "9823456781",
        "items": [
            {"food_id": 104, "name": "Mysore Masala Dosa", "quantity": 2, "price": 95.0, "subtotal": 190.0}
        ],
        "total_amount": 190.0,
        "status": "Preparing",
        "priority": 2,
        "order_time": "12:20 PM"
    },
    {
        "order_id": 503,
        "customer_name": "Diya Mehta",
        "phone": "9812345678",
        "items": [
            {"food_id": 102, "name": "Paneer Tikka Pizza", "quantity": 1, "price": 180.0, "subtotal": 180.0},
            {"food_id": 106, "name": "Peri Peri French Fries", "quantity": 1, "price": 70.0, "subtotal": 70.0}
        ],
        "total_amount": 250.0,
        "status": "Pending",
        "priority": 1,
        "order_time": "12:25 PM"
    },
    {
        "order_id": 504,
        "customer_name": "Rohan Verma",
        "phone": "9898989898",
        "items": [
            {"food_id": 105, "name": "Veg Hakka Noodles", "quantity": 1, "price": 120.0, "subtotal": 120.0}
        ],
        "total_amount": 120.0,
        "status": "Pending",
        "priority": 3,
        "order_time": "12:30 PM"
    }
]
