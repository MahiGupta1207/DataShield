import pandas as pd
from quality_checks import run_all_checks
df = pd.read_csv("data/processed/cleaned_vulnerabilities.csv")
results = run_all_checks(df)
