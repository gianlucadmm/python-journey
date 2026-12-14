coke_price = 50
amount_due = 50
amount_inserted = 0
allowed_denominations = [25, 10, 5]
while amount_inserted < coke_price:
    print(f"Amount Due: {amount_due}")
    inserted_coin = int(input("Insert Coin: "))
    if inserted_coin not in allowed_denominations:
        continue
    amount_inserted += inserted_coin
    amount_due -= inserted_coin
    if amount_inserted >= coke_price:
        change_owed = amount_inserted - coke_price
        print(f"Change Owed : {change_owed}")