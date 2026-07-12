from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Orders")

ORDERS = {
    8821: {
        "order_id": 8821,
        "item": "Wireless Headphones",
        "status": "shipped",
        "tracking": "TRK-99821",
        "eta": "July 14, 2026",
    },
    5500: {
        "order_id": 5500,
        "item": "USB-C Cable",
        "status": "processing",
        "tracking": None,
        "eta": "July 16, 2026",
    },
}


@mcp.tool()
def get_order(order_id: int) -> str:
    """Get order details by order_id (item, status, ETA)."""
    order = ORDERS.get(order_id)
    if not order:
        return f"Order {order_id} not found"
    return (
        f"Order {order['order_id']}: {order['item']} | "
        f"status={order['status']} | eta={order['eta']}"
    )


@mcp.tool()
def track_shipment(order_id: int) -> str:
    """Track shipment for an order using order_id."""
    order = ORDERS.get(order_id)
    if not order:
        return f"Order {order_id} not found"
    if not order["tracking"]:
        return f"Order {order_id} is not shipped yet (status: {order['status']})"
    return (
        f"Shipment for order {order_id}: tracking={order['tracking']}, "
        f"status={order['status']}, eta={order['eta']}"
    )


if __name__ == "__main__":
    mcp.run()
