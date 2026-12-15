from risk_classifier import classify_transaction

if __name__ == "__main__":
    for value in [5_000, 75_000, 250_000, 750_000]:
        print(value, classify_transaction(value))
