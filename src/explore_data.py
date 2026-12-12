import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

accounts_file = project_folder / "data" / "raw" / "accounts.csv"
payments_file = project_folder / "data" / "raw" / "payments.csv"
contacts_file = project_folder / "data" / "raw" / "contacts.csv"

accounts = pd.read_csv(accounts_file)
payments = pd.read_csv(payments_file)
contacts = pd.read_csv(contacts_file)

datasets = {"Accounts" : accounts,
            "Payments" : payments,
            "Contacts" : contacts}

for dataset_name, df in datasets.items():
    print(f"\n --- {dataset_name} ---")
    print(f"rows : {df.shape[0]}")
    print(f"columns : {df.shape[1]}")
    print("column names:")
    print(df.columns.tolist())
    print("Missing Values:")
    print(df.isna().sum())

