# STARTER MODULE – repeated validation is intentional.
def process_transfer(amount, customer_id):
    if amount <= 0:
        raise ValueError("Invalid amount")
    if not customer_id:
        raise ValueError("Invalid customer")
    print("Transfer processed:", amount)
