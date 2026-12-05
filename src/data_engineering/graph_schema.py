

# Graph schema for PaySim fraud detection project

# Node labels
CUSTOMER = "Customer"
MERCHANT = "Merchant"

# Unique node identifier
NODE_ID_PROPERTY = "account_id"

# Relationship definition
RELATIONSHIP_TYPE = "SENT_TO"

# Transaction properties
TRANSACTION_PROPERTIES = [
    "transaction_id",
    "amount",
    "transaction_type",
    "step",
    "is_fraud"
]

# Source dataset columns
SENDER_COLUMN = "nameOrig"
RECEIVER_COLUMN = "nameDest"

# Transaction ID generation strategy
TRANSACTION_ID_PREFIX = "TXN_"


def get_node_label(account_id):
    """Determine whether an account is a customer or merchant."""

    account_id = str(account_id)

    if account_id.startswith("C"):
        return CUSTOMER

    if account_id.startswith("M"):
        return MERCHANT

    raise ValueError(f"Unknown account type: {account_id}")


def generate_transaction_id(row_index):
    """Generate a unique ID using the original dataset row index."""

    return f"{TRANSACTION_ID_PREFIX}{row_index}"


def display_graph_schema():

    print("========== GRAPH SCHEMA ==========")

    print("\nNODE TYPES:")
    print(f"- {CUSTOMER}")
    print(f"- {MERCHANT}")

    print("\nNODE IDENTIFIER:")
    print(NODE_ID_PROPERTY)

    print("\nRELATIONSHIP:")
    print(RELATIONSHIP_TYPE)

    print("\nTRANSACTION PROPERTIES:")

    for prop in TRANSACTION_PROPERTIES:
        print(f"- {prop}")


if __name__ == "__main__":
    display_graph_schema()
