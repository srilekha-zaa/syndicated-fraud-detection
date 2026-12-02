
from src.data_engineering.load_dataset import load_dataset


def analyze_fraud_by_type(df):

    print("\n========== FRAUD ANALYSIS BY TRANSACTION TYPE ==========")

    # Group transactions by type and calculate statistics
    fraud_analysis = df.groupby("type").agg(
        total_transactions=("isFraud", "count"),
        fraudulent_transactions=("isFraud", "sum")
    )

    # Calculate fraud percentage for each transaction type
    fraud_analysis["fraud_percentage"] = (
        fraud_analysis["fraudulent_transactions"]
        / fraud_analysis["total_transactions"]
    ) * 100

    # Display the analysis
    print("\nFraud Analysis:")
    print(fraud_analysis.to_string())

    # Identify the transaction type with the highest number of frauds
    highest_fraud_type = fraud_analysis[
        "fraudulent_transactions"
    ].idxmax()

    print("\nTransaction type with the highest number of frauds:")
    print(highest_fraud_type)

    print(
        "Number of fraudulent transactions:",
        fraud_analysis.loc[highest_fraud_type, "fraudulent_transactions"]
    )


if __name__ == "__main__":

    df = load_dataset()

    analyze_fraud_by_type(df)
