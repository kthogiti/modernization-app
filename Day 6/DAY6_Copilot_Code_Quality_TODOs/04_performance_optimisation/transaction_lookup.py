# STARTER IMPLEMENTATION – nested lookup is the optimization target.
def find_approved_transactions(transactions, approved_ids):
    approved_transactions = []
    for transaction in transactions:
        for approved_id in approved_ids:
            if transaction["id"] == approved_id:
                approved_transactions.append(transaction)
    return approved_transactions
