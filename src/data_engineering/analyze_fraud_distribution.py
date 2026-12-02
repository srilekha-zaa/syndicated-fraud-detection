
from src.data_engineering.load_dataset import load_dataset


def analyze_fraud_distribution(df):
    print("\n========== FRAUD DISTRIBUTION ==========")

    # Count legitimate and fraudulent transactions
    fraud_counts = df["isFraud"].value_counts()

    normal_count = fraud_counts.get(0, 0)
    fraud_count = fraud_counts.get(1, 0)

    # Calculate percentages
    total_transactions = len(df)

    normal_percentage = (normal_count / total_transactions) * 100
    fraud_percentage = (fraud_count / total_transactions) * 100

    # Display results
    print(f"Total Transactions: {total_transactions:,}")
    print(f"Legitimate Transactions: {normal_count:,} ({normal_percentage:.4f}%)")
    print(f"Fraudulent Transactions: {fraud_count:,} ({fraud_percentage:.4f}%)")


if __name__ == "__main__":
    df = load_dataset()
    analyze_fraud_distribution(df)
