
from pathlib import Path
import sys

# Add project root to Python's search path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT))

from src.data_engineering.load_dataset import load_dataset


def analyze_transaction_types(df):

    print("\n========== TRANSACTION TYPE ANALYSIS ==========")

    # Count transactions belonging to each type
    type_counts = df["type"].value_counts()

    # Calculate percentage of each transaction type
    type_percentages = df["type"].value_counts(normalize=True) * 100

    # Display the results
    print("\nTransaction Type Distribution:")

    for transaction_type, count in type_counts.items():

        percentage = type_percentages[transaction_type]

        print(
            f"{transaction_type}: "
            f"{count:,} transactions "
            f"({percentage:.2f}%)"
        )


if __name__ == "__main__":

    df = load_dataset()

    analyze_transaction_types(df)
