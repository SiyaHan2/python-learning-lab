def classify(profit_margin):
    if profit_margin < 0:
        return "Reject"
    elif profit_margin < 10:
        return "Renegotiate"
    elif profit_margin < 20:
        return "Accept"
    else:
        return "High Priority"
orders = [
    {"name": "Order A", "usd": 8000, "rate": 17.50, "cost": 115000},
    {"name": "Order B", "usd": 8000, "rate": 17.50, "cost": 150000},
    {"name": "Order C", "usd": 8000, "rate": 17.50, "cost": 140000},
    {"name": "Order D", "usd": 13000, "rate": 18.00, "cost": 182000}
]

total_revenue = 0
total_cost = 0
total_profit = 0
accepted = 0
rejected = 0
renegotiate = 0
high_priority = 0

accepted_profit = 0
excluded_loss = 0

for order in orders:
    revenue = order["usd"] * order["rate"]
    cost = order["cost"]
    profit = revenue - cost
    profit_margin = (profit / revenue) * 100
    classification = classify(profit_margin)
    
    total_revenue += revenue
    total_cost += cost
    total_profit += profit
    if classification == "Accept":
        accepted += 1
        accepted_profit += profit

    elif classification == "Reject":
        rejected += 1
        excluded_loss += abs(profit)

    elif classification == "Renegotiate":
        renegotiate += 1

    elif classification == "High Priority":
        high_priority += 1
        accepted_profit += profit
    print(order["name"])
    print(f"Revenue: R{revenue:,.2f}")
    print(f"Profit: R{profit:,.2f}")
    print(f"Profit margin: {profit_margin:.2f}%")
    print(f"Classification: {classification}")
    print()
    print("--- PORTFOLIO SUMMARY ---")
print("--- CLASSIFICATION SUMMARY ---")
print(f"Accepted: {accepted}")
print(f"Rejected: {rejected}")
print(f"Renegotiate: {renegotiate}")
print(f"High Priority: {high_priority}")
print(f"Accepted-order profit: R{accepted_profit:,.2f}")
print(f"Projected loss excluded: R{excluded_loss:,.2f}")
print(f"Total revenue: R{total_revenue:,.2f}")
print(f"Total cost: R{total_cost:,.2f}")
print(f"Total profit: R{total_profit:,.2f}")