# STARTER IMPLEMENTATION – readability target.
def calc(a, b, c):
    x = 0
    if a == "GOLD":
        x = b * 0.10
    elif a == "SILVER":
        x = b * 0.05
    else:
        x = b * 0.02
    if c == True:
        x = x + 500
    if x > 5000:
        return "HIGH"
    else:
        return "LOW"
