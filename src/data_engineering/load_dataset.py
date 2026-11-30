
from pathlib import Path
import pandas as pd

# Locate the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Dataset file path
DATASET_PATH = PROJECT_ROOT / "data" / "raw" / "PS_20174392719_1491204439457_log.csv"


def load_dataset():
    """Load the PaySim transaction dataset."""

    print("Loading PaySim dataset...")

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found at: {DATASET_PATH}"
        )

    df = pd.read_csv(DATASET_PATH)

    print("\nDataset loaded successfully!")
    print(f"Number of rows: {df.shape[0]:,}")
    print(f"Number of columns: {df.shape[1]}")

    print("\nFirst five records:")
    print(df.head())

    return df


if __name__ == "__main__":
    load_dataset()
