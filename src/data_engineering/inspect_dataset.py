from pathlib import Path
import sys

# Add the project root directory to Python's search path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT))

from src.data_engineering.load_dataset import load_dataset
def inspect_basic_info(df):
    print("\n========== DATASET OVERVIEW ==========")

    # Display number of rows and columns
    print(f"\nDataset shape: {df.shape}")

    # Display all column names
    print("\nColumn names:")
    print(df.columns.tolist())

    # Display data types
    print("\nColumn data types:")
    print(df.dtypes)
    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Transactions:")
    print(df.duplicated().sum())
if __name__ == "__main__":
        df = load_dataset()
        inspect_basic_info(df)