from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Account")

CUSTOMERS = {
    42: {
        "customer_id": 42,
        "name": "Alex Kumar",
        "email": "alex@example.com",
        "plan": "Pro",
    },
    17: {
        "customer_id": 17,
        "name": "Priya Shah",
        "email": "priya@example.com",
        "plan": "Basic",
    },
}

ADDRESSES = {
    42: "42 Park Street, Mumbai, India",
    17: "17 Lake Road, Bengaluru, India",
}


@mcp.tool()
def get_customer(customer_id: int) -> str:
    """Get customer profile by customer_id."""
    customer = CUSTOMERS.get(customer_id)
    if not customer:
        return f"Customer {customer_id} not found"
    return (
        f"Customer {customer['customer_id']}: {customer['name']} | "
        f"email={customer['email']} | plan={customer['plan']}"
    )


@mcp.tool()
def get_address(customer_id: int) -> str:
    """Get shipping address for a customer by customer_id."""
    address = ADDRESSES.get(customer_id)
    if not address:
        return f"No address found for customer {customer_id}"
    return f"Shipping address for customer {customer_id}: {address}"


if __name__ == "__main__":
    mcp.run()
