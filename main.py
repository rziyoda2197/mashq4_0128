PIN = "1234"
balance = 1_000_000

def login():
    for _ in range(3):
        if input("PIN: ") == PIN:
            return True
        print("❌ Xato PIN")
    return False

def withdraw(amount):
    global balance
    if amount <= balance:
        balance -= amount
    else:
        print("❌ Mablag‘ yetarli emas")

if login():
    withdraw(200000)
    print("💳 Balans:", balance)
