import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

accounts_file = project_folder / "data" / "raw" / "accounts.csv"
payments_file = project_folder/"data"/"raw"/"payments.csv"
contacts_file = project_folder / "data" / "raw" / "contacts.csv"

contacts = pd.read_csv(contacts_file)

print(f"Reading file from: {accounts_file}")

accounts = pd.read_csv(accounts_file)
payments = pd.read_csv(payments_file)

duplicate_accounts = accounts.duplicated(subset="account_id").sum()

accounts_clean = accounts.drop_duplicates(subset="account_id", keep="first").copy()
missing_balance_count = accounts_clean["current_balance"].isna().sum()
rejected_accounts = accounts_clean[accounts_clean["current_balance"].isna()].copy()
accounts_clean = accounts_clean[accounts_clean["current_balance"].notna()].copy()
accounts_clean["product_type"] = accounts_clean["product_type"].str.strip()
accounts_clean["province"] = accounts_clean["province"].str.strip().str.upper()
accounts_clean["account_status"] = accounts_clean["account_status"].str.strip().str.title()
accounts_clean["due_date"] = pd.to_datetime(accounts_clean["due_date"], errors = "coerce")
invalid_date_count = accounts_clean["due_date"].isna().sum()

clean_accounts_file = (project_folder / "data" / "output" / "accounts_clean.csv")
rejected_accounts_file = (project_folder / "data" / "output" / "accounts_rejected.csv")

clean_payments_file = (project_folder / "data" / "output" / "payments_clean.csv")
rejected_payments_file = (project_folder / "data" / "output" / "payments_rejected.csv")

clean_contacts_file = (project_folder / "data" / "output" / "contacts_clean.csv")
rejected_contacts_file = (project_folder / "data" / "output" / "contacts_rejected.csv")


accounts_clean.to_csv(clean_accounts_file, index=False, date_format="%Y-%m-%d")
rejected_accounts.to_csv(rejected_accounts_file, index=False)

print(f"Rows before cleaning: {len(accounts)}")
print(f"Duplicate account IDs: {duplicate_accounts}")
print(f"Rows after removing duplicates : {len(accounts_clean)}")
print(f"Missing current balances : {missing_balance_count}")
print(f"Rejected Accounts : {len(rejected_accounts)}")
print(f"Valid Accounts Remaining : {len(accounts_clean)}")
print(f"Products: {accounts_clean['product_type'].unique()}")
print(f"Provinces: {accounts_clean['province'].unique()}")
print(f"Statuses: {accounts_clean['account_status'].unique()}")
print(f"Invalid due dates: {invalid_date_count}")
print(accounts_clean.dtypes)

print("Created: accounts_clean.csv")
print("Created: accounts_rejected.csv")

duplicate_payments = payments.duplicated(subset="payment_id").sum()

payments_clean = payments.drop_duplicates(subset="payment_id", keep="first").copy()

payments_clean["payment_date"] = pd.to_datetime(payments_clean["payment_date"], errors="coerce")

reporting_date = pd.Timestamp("2026-11-15")

missing_payment_count = (payments_clean["payment_amount"].isna().sum())

negative_payment_count = (payments_clean["payment_amount"] < 0).sum()

future_payment_count = (payments_clean["payment_date"] > reporting_date).sum()

invalid_payment_mask = (payments_clean["payment_amount"].isna() 
                        | (payments_clean["payment_amount"] < 0) 
                        | payments_clean["payment_date"].isna()
                        | (payments_clean["payment_date"] > reporting_date)
                       )

rejected_payments = payments_clean[invalid_payment_mask].copy()

payments_clean = payments_clean[~invalid_payment_mask].copy()

payments_clean["payment_method"] = (payments_clean["payment_method"].str.strip().str.title())


print("\n--- Payment validation ---")
print(f"Payment rows before cleaning: {len(payments)}")
print(f"Duplicate payment IDs: {duplicate_payments}")
print(f"Rows after removing payment duplicates: {len(payments_clean)}")
print(f"Missing payment amounts: {missing_payment_count}")
print(f"Negative payment amounts: {negative_payment_count}")
print(f"Future payment dates: {future_payment_count}")
print(f"Rejected payments: {len(rejected_payments)}")
print(f"Valid payments remaining: {len(payments_clean)}")
print(f"Payment methods: "f"{payments_clean['payment_method'].unique()}")

duplicate_contacts = contacts.duplicated(subset="contact_id").sum()

contacts_clean = contacts.drop_duplicates(subset="contact_id", keep="first").copy()
contacts_clean["contact_date"] = pd.to_datetime(contacts_clean["contact_date"], errors="coerce")
missing_outcome_count = contacts_clean["contact_outcome"].isna().sum()
future_contact_count = (contacts_clean["contact_date"] > reporting_date).sum()
invalid_contact_mask = (contacts_clean["contact_outcome"].isna()
                        | contacts_clean["contact_date"].isna()
                        | (contacts_clean["contact_date"] > reporting_date)
                       )

rejected_contacts = contacts_clean[invalid_contact_mask].copy()
contacts_clean = contacts_clean[~invalid_contact_mask].copy()
contacts_clean["contact_channel"] = (contacts_clean["contact_channel"].str.strip()
                                     .str.title().replace({"Sms": "SMS"}))


print("\n--- Contact data ---")
print(f"Contact rows before cleaning: {len(contacts)}")
print(f"Duplicate contact IDs: {duplicate_contacts}")
print(f"Contact rows after duplicate removal: {len(contacts_clean)}")
print(f"Missing contact outcomes: {missing_outcome_count}")
print(f"Future contact dates: {future_contact_count}")
print(f"Rejected contacts: {len(rejected_contacts)}")
print(f"Valid contacts remaining: {len(contacts_clean)}")
print(f"Contact channels: {contacts_clean['contact_channel'].unique()}")

payments_clean.to_csv(clean_payments_file, index=False, date_format="%Y-%m-%d")
rejected_payments.to_csv(rejected_payments_file, index=False, date_format="%Y-%m-%d")

print("Created: payments_clean.csv")
print("Created: payments_rejected.csv")


contacts_clean.to_csv(clean_contacts_file, index=False, date_format="%Y-%m-%d")
rejected_contacts.to_csv(rejected_contacts_file, index=False, date_format="%Y-%m-%d")

print("Created: contacts_clean.csv")
print("Created: contacts_rejected.csv")