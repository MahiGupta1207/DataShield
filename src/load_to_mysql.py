import pandas as pd
from mysql_connection import create_connection
df = pd.read_csv("data/processed/cleaned_vulnerabilities.csv")
columns = [
    "cveID", "vendorProject", "product", "vulnerabilityName",
    "dateAdded", "shortDescription", "requiredAction", "dueDate",
    "knownRansomwareCampaignUse", "forensicTriage", "notes", "cwes"
]
df = df[columns]
df = df.astype(object).where(pd.notna(df), None)
for column in ["dateAdded", "dueDate"]:
    df[column] = pd.to_datetime(df[column], errors="coerce")
    df[column] = df[column].apply(
        lambda x: x.date() if pd.notna(x) else None
    )
connection = create_connection()
cursor = connection.cursor()
cursor.execute("SELECT * FROM vulnerabilities")
existing_records = cursor.fetchall()
existing_df = pd.DataFrame(existing_records, columns=columns)
print("Existing records in MySQL:", len(existing_df))
new_records = df[~df["cveID"].isin(existing_df["cveID"])]
common_records = df[df["cveID"].isin(existing_df["cveID"])]
print("New records detected:", len(new_records))
print("Existing records to compare:", len(common_records))
existing_df = existing_df.set_index("cveID")
common_records = common_records.set_index("cveID")
updated_records = []
for cve_id in common_records.index:
    if not common_records.loc[cve_id].equals(existing_df.loc[cve_id]):
        updated_records.append(cve_id)
print("Updated records detected:", len(updated_records))
updated_df = df[df["cveID"].isin(updated_records)]
records_to_load = pd.concat([new_records, updated_df])
query = """
INSERT INTO vulnerabilities (
    cveID, vendorProject, product, vulnerabilityName,
    dateAdded, shortDescription, requiredAction, dueDate,
    knownRansomwareCampaignUse, forensicTriage, notes, cwes
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
ON DUPLICATE KEY UPDATE
    vendorProject = VALUES(vendorProject),
    product = VALUES(product),
    vulnerabilityName = VALUES(vulnerabilityName),
    dateAdded = VALUES(dateAdded),
    shortDescription = VALUES(shortDescription),
    requiredAction = VALUES(requiredAction),
    dueDate = VALUES(dueDate),
    knownRansomwareCampaignUse = VALUES(knownRansomwareCampaignUse),
    forensicTriage = VALUES(forensicTriage),
    notes = VALUES(notes),
    cwes = VALUES(cwes)
"""
data = [tuple(row) for row in records_to_load.values]
cursor.executemany(query, data)
connection.commit()
print("Data loaded successfully!")
print("Updated records to load:", len(updated_df))
cursor.close()
connection.close()
