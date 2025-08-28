from agents import function_tool


@function_tool
def get_order_status(order_id: str):
    """Fetch the status of an order by its ID."""
    if not order_id:
        return "Order ID is required."
    # Simulate fetching order status
    order_status = {
        "123": "Shipped",
        "456": "In Transit",
        "789": "Delivered",
    }

    return order_status.get(order_id, "Unknown Order ID")