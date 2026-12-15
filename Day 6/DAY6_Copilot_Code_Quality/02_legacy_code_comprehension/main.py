from account_processor import process_accounts, generate_account_summary

accounts = [
    {"id": "A101", "balance": 5000, "type": "SAVINGS"},
    {"id": "A102", "balance": 500, "type": "CURRENT"},
    {"id": "A103", "balance": 10000, "type": "SAVINGS"},
    {"id": "A104", "balance": 2000, "type": "CURRENT"},
]

results = process_accounts(accounts)

print("Account Details:")
for result in results:
    print(result)

print("\nAccount Summary:")
print(generate_account_summary(results))
