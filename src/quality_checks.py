import pandas as pd
def check_required_columns(df):
    required_columns=['cveID','vendorProject','product','dateAdded','dueDate']
    missing_columns=[]
    for column in required_columns:
        if column not in df.columns:
            missing_columns.append(column)
    if len(missing_columns)==0:
        print('All required columns are present.')
    else:
        print('Missing columns:',missing_columns)
    return len(missing_columns)==0
def check_missing_values(df):
    missing_values=df.isnull().sum()
    print('\nMissing Values in each column:')
    print(missing_values)
    return missing_values
def check_duplicate_cves(df):
    duplicate_cves = df[df['cveID'].duplicated(keep=False)]
    print('\nDuplicate CVE IDs:', len(duplicate_cves))
    if not duplicate_cves.empty:
        print(duplicate_cves['cveID'])
    return duplicate_cves
def check_cve_format(df):
    invalid_cves = df[
        ~df['cveID'].astype('string').str.match(
            r"^CVE-\d{4}-\d{4,}$",
            na=False
        )
    ]
    print('\nInvalid CVE IDs:', len(invalid_cves))
    if not invalid_cves.empty:
        print(invalid_cves['cveID'])
    return invalid_cves
def check_date_logic(df):
    date_added = pd.to_datetime(df['dateAdded'], errors='coerce')
    due_date = pd.to_datetime(df['dueDate'], errors='coerce')
    invalid_dates = df[
        date_added.isna() |
        due_date.isna() |
        (due_date < date_added)
    ]
    print('\nInvalid Date Records:', len(invalid_dates))
    if not invalid_dates.empty:
        print(invalid_dates[['cveID', 'dateAdded', 'dueDate']])
    return invalid_dates
def run_all_checks(df):
    print("\n========== DATA QUALITY CHECKS ==========\n")

    required_columns_valid = check_required_columns(df)
    missing_values = check_missing_values(df)
    duplicate_cves = check_duplicate_cves(df)
    invalid_cves = check_cve_format(df)
    invalid_dates = check_date_logic(df)

    print("\n========== QUALITY CHECK SUMMARY ==========")
    print("Required columns valid:", required_columns_valid)
    print("Total missing values:", missing_values.sum())
    print("Duplicate CVE records:", len(duplicate_cves))
    print("Invalid CVE records:", len(invalid_cves))
    print("Invalid date records:", len(invalid_dates))

    quality_passed = (
        required_columns_valid and
        missing_values.sum() == 0 and
        len(duplicate_cves) == 0 and
        len(invalid_cves) == 0 and
        len(invalid_dates) == 0
    )

    print("\nOverall Quality Status:", "PASSED" if quality_passed else "FAILED")

    return {
        "required_columns_valid": required_columns_valid,
        "missing_values": missing_values,
        "duplicate_cves": duplicate_cves,
        "invalid_cves": invalid_cves,
        "invalid_dates": invalid_dates,
        "quality_passed": quality_passed
    }