import pandas as pd
from cleaning import clean_massage_data

INPUT_PATH  = "data/raw/updated_merged_massage_clients.csv"
OUTPUT_PATH = "data/raw/cleaned_massage_data.csv"


def main() -> None:
  raw_df = pd.read_csv(INPUT_PATH)
  cleaned_df = clean_massage_data(raw_df)
  cleaned_df.to_csv(OUTPUT_PATH, index=False)
  print(f"Cleaned {len(cleaned_df):,} rows -> {OUTPUT_PATH}")


if __name__ == "__main__":
  main()
