
from src.data_engineering.load_dataset import load_dataset


def analyze_entity_types(df):
    print("\n========== ENTITY TYPE ANALYSIS ==========")

    # Extract unique sender and receiver account IDs
    senders = df["nameOrig"].dropna().astype(str).unique()
    receivers = df["nameDest"].dropna().astype(str).unique()

    # Identify account types using their prefixes
    sender_types = {}
    receiver_types = {}

    for account in senders:
        prefix = account[0]
        sender_types[prefix] = sender_types.get(prefix, 0) + 1

    for account in receivers:
        prefix = account[0]
        receiver_types[prefix] = receiver_types.get(prefix, 0) + 1

    print("\nUnique Sender Accounts by Prefix:")
    for prefix, count in sorted(sender_types.items()):
        print(f"{prefix}: {count:,}")

    print("\nUnique Receiver Accounts by Prefix:")
    for prefix, count in sorted(receiver_types.items()):
        print(f"{prefix}: {count:,}")

    print("\nAccount Prefixes Found:")
    print("Sender prefixes:", sorted(sender_types.keys()))
    print("Receiver prefixes:", sorted(receiver_types.keys()))


if __name__ == "__main__":
    df = load_dataset()
    analyze_entity_types(df)
