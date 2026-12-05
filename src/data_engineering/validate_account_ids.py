
from src.data_engineering.load_dataset import load_dataset
from src.data_engineering.graph_schema import get_node_label

def validate_account_ids():

    print("Loading dataset for account ID validation...")

    df = load_dataset()

    print("\nValidating sender account IDs...")

    invalid_senders = df[
        ~df["nameOrig"].astype(str).str.startswith("C")
    ]

    print(f"Invalid sender IDs: {len(invalid_senders):,}")

    print("\nValidating receiver account IDs...")

    valid_receivers = (
        df["nameDest"].astype(str).str.startswith("C") |
        df["nameDest"].astype(str).str.startswith("M")
    )

    invalid_receivers = df[~valid_receivers]

    print(f"Invalid receiver IDs: {len(invalid_receivers):,}")

    print("\nTesting graph node classification...")

    sample_accounts = (
        pd.concat([df["nameOrig"].head(5), df["nameDest"].head(5)])
        .drop_duplicates()
    )

    for account_id in sample_accounts:
        print(f"{account_id} -> {get_node_label(account_id)}")

    print("\n========== VALIDATION SUMMARY ==========")

    if len(invalid_senders) == 0 and len(invalid_receivers) == 0:
        print("All account IDs follow the expected format.")
    else:
        print("Unexpected account IDs found. Further inspection required.")


if __name__ == "__main__":
    import pandas as pd
    validate_account_ids()
