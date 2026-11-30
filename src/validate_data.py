import pandas as pd
import logging
import sys
from quality_checks import check_required_columns, run_all_checks
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
file_path = "data/raw/known_exploited_vulnerabilities.csv"
try:
    df = pd.read_csv(file_path)
    print("Dataset loaded successfully!")
    logging.info("Dataset loaded successfully")
except FileNotFoundError:
    print("Error: CSV file not found!")
    logging.error("CSV file not found")
    sys.exit(1)
except Exception as e:
    print("Something went wrong:", e)
    logging.error("Unexpected error: %s", e)
    sys.exit(1)
print('Total Rows:', len(df))
print('Total Columns:', len(df.columns))
print('\nColumn Names:')
print(df.columns.tolist())
if not check_required_columns(df):
    logging.error("Required columns are missing")
    sys.exit(1)
logging.info("Required columns check passed")
date_columns = ['dateAdded', 'dueDate']
for column in date_columns:
    df[column] = pd.to_datetime(df[column], errors='coerce')
df['cwes'] = df['cwes'].fillna('Unknown')
print('\nMissing CWE values after handling:')
print(df['cwes'].isnull().sum())
logging.info("Missing CWE values handled")
quality_results = run_all_checks(df)
if not quality_results["quality_passed"]:
    print("\nData quality checks failed! Pipeline stopped.")
    logging.error("Data quality checks failed. Pipeline stopped.")
    sys.exit(1)
logging.info("All data quality checks passed")
output_path = "data/processed/cleaned_vulnerabilities.csv"
df.to_csv(output_path, index=False)
logging.info("Cleaned dataset saved successfully")
print('\nCleaned dataset saved successfully!!')
print('Output location:', output_path)
cleaned_df = pd.read_csv(output_path)
print('\n--- Final Dataset Verification ---')
print('Rows:', cleaned_df.shape[0])
print('Columns:', cleaned_df.shape[1])
print('Missing CWE values:', cleaned_df["cwes"].isnull().sum())
print('Duplicate CVE IDs:', cleaned_df["cveID"].duplicated().sum())
logging.info("Final dataset verification completed")
print("\nData validation and cleaning completed successfully!")