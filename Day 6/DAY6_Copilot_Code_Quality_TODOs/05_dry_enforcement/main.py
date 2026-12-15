from payment import process_payment
from refund import process_refund
from fund_transfer import process_transfer

if __name__ == "__main__":
    process_payment(100, "C101")
    process_refund(50, "C101")
    process_transfer(200, "C102")
