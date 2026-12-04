
# Graph schema for PaySim fraud detection project

# Node labels
CUSTOMER = "Customer"
MERCHANT = "Merchant"

# Unique identifier for account nodes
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


def display_graph_schema():
    print("========== GRAPH SCHEMA ==========")

    print("\nNODE TYPES:")
    print(f"1. {CUSTOMER}")
    print(f"2. {MERCHANT}")

    print("\nNODE IDENTIFIER:")
    print(NODE_ID_PROPERTY)

    print("\nRELATIONSHIP:")
    print(RELATIONSHIP_TYPE)

    print("\nTRANSACTION PROPERTIES:")
    for prop in TRANSACTION_PROPERTIES:
        print(f"- {prop}")


if __name__ == "__main__":
    display_graph_schema()
