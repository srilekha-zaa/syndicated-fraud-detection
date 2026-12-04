
from src.data_engineering.load_dataset import load_dataset


def identify_entities(df):

    print("\n========== SENDER AND RECEIVER ENTITY ANALYSIS ==========")

    # Extract sender and receiver account IDs
    senders = df["nameOrig"]
    receivers = df["nameDest"]

    # Count unique sender and receiver accounts
    unique_senders = senders.nunique()
    unique_receivers = receivers.nunique()

    # Combine both columns to identify all unique accounts
    all_entities = pd.concat(
        [senders, receivers],
        ignore_index=True
    ).drop_duplicates()

    total_unique_entities = len(all_entities)

    # Find accounts appearing as both sender and receiver
    sender_set = set(senders.unique())
    receiver_set = set(receivers.unique())

    common_entities = sender_set.intersection(receiver_set)

    # Display entity statistics
    print("\nENTITY SUMMARY")
    print("------------------------------")
    print(f"Total transactions       : {len(df):,}")
    print(f"Unique sender accounts   : {unique_senders:,}")
    print(f"Unique receiver accounts : {unique_receivers:,}")
    print(f"Total unique entities    : {total_unique_entities:,}")
    print(f"Common sender/receiver accounts: {len(common_entities):,}")

    # Identify most active senders
    print("\nTOP 10 MOST ACTIVE SENDERS")
    print("------------------------------")
    print(senders.value_counts().head(10).to_string())

    # Identify most active receivers
    print("\nTOP 10 MOST ACTIVE RECEIVERS")
    print("------------------------------")
    print(receivers.value_counts().head(10).to_string())


if __name__ == "__main__":

    import pandas as pd

    df = load_dataset()

    identify_entities(df)
