profits = [25000, -10000, 0, 14000, 31000]

total_profit = 0
accepted = 0
rejected = 0
renegotiate = 0

for profit in profits:
    if profit < 0:
        rejected += 1
        continue

    elif profit == 0:
        renegotiate += 1
        continue

    total_profit += profit
    accepted += 1

print(f"Accepted orders: {accepted}")
print(f"Rejected orders: {rejected}")
print(f"Renegotiate orders: {renegotiate}")
print(f"Accepted profit: R{total_profit:,.2f}")