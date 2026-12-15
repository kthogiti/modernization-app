# LEGACY SOURCE FOR ANALYSIS – this is the application to understand.
def process_accounts(accounts):
    results = []

    for account in accounts:
        balance = account["balance"]
        account_type = account["type"]

        if account_type == "SAVINGS":
            interest = balance * 0.04
        elif account_type == "CURRENT":
            interest = balance * 0.01
        else:
            interest = 0

        if balance < 1000:
            status = "LOW_BALANCE"
        else:
            status = "ACTIVE"

        results.append({
            "account_id": account["id"],
            "balance": balance,
            "interest": interest,
            "status": status
        })

    return results


def calculate_total_interest(results):
    total = 0
    for result in results:
        total += result["interest"]
    return total


def generate_account_summary(results):
    total_accounts = len(results)
    active_accounts = 0
    low_balance_accounts = 0

    for result in results:
        if result["status"] == "ACTIVE":
            active_accounts += 1
        else:
            low_balance_accounts += 1

    return {
        "total_accounts": total_accounts,
        "active_accounts": active_accounts,
        "low_balance_accounts": low_balance_accounts,
        "total_interest": calculate_total_interest(results)
    }
