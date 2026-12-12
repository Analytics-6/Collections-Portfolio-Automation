import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

portfolio_file = (project_folder / "data" / "output" / "collections_portfolio.csv")

portfolio = pd.read_csv(portfolio_file)

print(portfolio)
print(f"Portfolio rows loaded: {len(portfolio)}")
print("\n--- Validation checks ---")

print(f"Rows: {portfolio.shape[0]}")
print(f"Columns: {portfolio.shape[1]}")
print(f"Duplicate account IDs: {portfolio['account_id'].duplicated().sum()}")
print(f"Missing account IDs: {portfolio['account_id'].isna().sum()}")

print(f"Missing current balances: {portfolio['current_balance'].isna().sum()}")
print(f"Missing remaining balances: {portfolio['remaining_balance'].isna().sum()}")
print(f"Negative remaining balances: {(portfolio['remaining_balance'] < 0).sum()}")

valid_priorities = ["Low", "Medium", "High", "Critical"]

invalid_priorities = (~portfolio["collection_priority"].isin(valid_priorities)).sum()

print(f"Invalid collection priorities: {invalid_priorities}")
print("\nPriority distribution:")
print(portfolio["collection_priority"].value_counts())

total_current_balance = portfolio["current_balance"].sum()
total_payments = portfolio["total_payments"].sum()
total_remaining_balance = portfolio["remaining_balance"].sum()

overall_collection_rate = (total_payments / total_current_balance * 100)

critical_accounts = (portfolio["collection_priority"] == "Critical").sum()

print("\n--- Portfolio KPIs ---")
print(f"Total current balance: ${total_current_balance:,.2f}")
print(f"Total payments: ${total_payments:,.2f}")
print(f"Total remaining balance: ${total_remaining_balance:,.2f}")
print(f"Overall collection rate: {overall_collection_rate:.2f}%")
print(f"Critical accounts: {critical_accounts}")

