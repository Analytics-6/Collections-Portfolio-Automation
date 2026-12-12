import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

payments_file = (project_folder/"data"/"output"/"payments_clean.csv")
payment_summary_file = (project_folder / "data" / "output" / "payment_summary.csv")

contacts_file = (project_folder / "data" / "output" / "contacts_clean.csv")
contact_summary_file = (project_folder / "data" / "output" / "contact_summary.csv")

accounts_file = (project_folder / "data" / "output" / "accounts_clean.csv")

portfolio_output_file = (project_folder/ "data"/ "output"/ "collections_portfolio.csv")



accounts = pd.read_csv(accounts_file)






payments = pd.read_csv(payments_file)

payments["payment_date"] = pd.to_datetime(payments["payment_date"])
payment_summary = payments.groupby("account_id", as_index = False).agg(
                                                                       total_payments = ("payment_amount", "sum"),
                                                                       payment_count = ("payment_id","count"),
                                                                       last_payment_date = ("payment_date", "max")
     
                                                                        )

portfolio = accounts.merge(payment_summary, on="account_id",how="left")

contacts = pd.read_csv(contacts_file)
contacts["contact_date"] = pd.to_datetime(contacts["contact_date"])
contacts["promise_to_pay"] = (contacts["contact_outcome"] == "Promise to Pay").astype(int)
contact_summary = contacts.groupby("account_id", as_index=False).agg(
                                                                     contact_count=("contact_id", "count"),
                                                                     last_contact_date=("contact_date", "max"),
                                                                     promise_to_pay_count=("promise_to_pay", "sum")
                                                                     )
portfolio = portfolio.merge(contact_summary,on="account_id",how="left")

numeric_columns = ["total_payments","payment_count","contact_count","promise_to_pay_count"]

portfolio[numeric_columns] = portfolio[numeric_columns].fillna(0)

portfolio["remaining_balance"] = (portfolio["current_balance"]- portfolio["total_payments"]).clip(lower=0)

portfolio["collection_rate_pct"] = (portfolio["total_payments"]/ portfolio["current_balance"]* 100).round(2)

reporting_date = pd.Timestamp("2026-11-15")

portfolio["due_date"] = pd.to_datetime(portfolio["due_date"])

portfolio["days_past_due"] = (reporting_date - portfolio["due_date"]).dt.days.clip(lower=0)

portfolio["delinquency_bucket"] = pd.cut(portfolio["days_past_due"],bins=[-1, 30, 60, 90, float("inf")],labels=["0–30 Days", "31–60 Days", "61–90 Days", "90+ Days"]
)

def assign_priority(row):
    if (
        row["days_past_due"] > 90
        and row["remaining_balance"] >= 10000
    ):
        return "Critical"
    elif row["days_past_due"] > 60:
        return "High"
    elif row["days_past_due"] > 30:
        return "Medium"
    else:
        return "Low"

portfolio["collection_priority"] = portfolio.apply(assign_priority,axis=1)

print(payment_summary)
print(f"Payment transactions loaded: {len(payments)}")
print(f"Accounts with payments: {len(payment_summary)}")

payment_summary.to_csv(payment_summary_file,index=False,date_format="%Y-%m-%d")

print("Created: payment_summary.csv")

print(f"Contact rows loaded: {len(contacts)}")

print("\n--- Contact summary ---")
print(contact_summary)
print(f"Accounts with contacts: {len(contact_summary)}")

contact_summary.to_csv(contact_summary_file,index=False,date_format="%Y-%m-%d")

print("Created: contact_summary.csv")


print(f"Clean account rows loaded: {len(accounts)}")
print("\n--- Accounts with payment summary ---")
print(portfolio)
print(f"Portfolio rows after payment join: {len(portfolio)}")

print("\n--- Complete portfolio ---")
print(portfolio)
print(f"Portfolio rows after contact join: {len(portfolio)}")

print(portfolio[["account_id","current_balance","total_payments","remaining_balance"]])

print(portfolio[["account_id","total_payments","current_balance","collection_rate_pct"]])

print(portfolio[["account_id","due_date","days_past_due"]])

print(portfolio[["account_id","days_past_due","delinquency_bucket"]])

print(portfolio[["account_id","remaining_balance","days_past_due","collection_priority"]])


portfolio.to_csv(portfolio_output_file,index=False,date_format="%Y-%m-%d")

print("Created: collections_portfolio.csv")
















