def classify(contamination, quality_approved, surplus_per_kg, cost, remaining_capital):

    if contamination or not quality_approved:
        return "Reject"

    elif surplus_per_kg < 0:
        return "Reject"

    elif cost > remaining_capital:
        return "Renegotiate"

    elif surplus_per_kg < 2:
        return "Renegotiate"

    elif surplus_per_kg < 3.50:
        return "Accept"

    else:
        return "High Priority"


suppliers = [
    {
        "name": "Supplier A",
        "logistics": 1500,
        "purchase_price": 10,
        "quantity": 1000,
        "contamination": False,
        "quality_approved": True
    },
    {
        "name": "Supplier B",
        "logistics": 4000,
        "purchase_price": 10,
        "quantity": 2000,
        "contamination": False,
        "quality_approved": True
    },
    {
        "name": "Supplier C",
        "logistics": 1000,
        "purchase_price": 10,
        "quantity": 1000,
        "contamination": True,
        "quality_approved": True
    },
    {
        "name": "Supplier D",
        "logistics": 1000,
        "purchase_price": 16,
        "quantity": 1000,
        "contamination": False,
        "quality_approved": True
    },
    {
        "name": "Supplier E",
        "logistics": 1000,
        "purchase_price": 10,
        "quantity": 1000,
        "contamination": False,
        "quality_approved": True
    }
]


# Commercial assumptions

buyer_price = 15
remaining_capital = 40000


# Portfolio accumulators

total_revenue = 0
total_cost = 0
total_profit = 0
total_quantity = 0

approved = []


# Assess each supplier

for supplier in suppliers:

    quantity = supplier["quantity"]

    cost = supplier["purchase_price"] * quantity + supplier["logistics"]

    revenue = quantity * buyer_price

    profit = revenue - cost

    surplus_per_kg = profit / quantity

    classification = classify(
        supplier["contamination"],
        supplier["quality_approved"],
        surplus_per_kg,
        cost,
        remaining_capital
    )

    if classification in ("Accept", "High Priority"):

        total_revenue += revenue
        total_cost += cost
        total_profit += profit
        total_quantity += quantity
        remaining_capital -= cost

        approved.append(supplier["name"])

    print(f"\n{supplier['name']}")
    print(f"Revenue: R{revenue:,.2f}")
    print(f"Cost: R{cost:,.2f}")
    print(f"Operating surplus: R{profit:,.2f}")
    print(f"Surplus per kg: R{surplus_per_kg:,.2f}")
    print(f"Classification: {classification}")
    print(f"Remaining capital: R{remaining_capital:,.2f}")


# Calculate portfolio surplus per kg

if total_quantity > 0:
    portfolio_surplus_per_kg = total_profit / total_quantity
else:
    portfolio_surplus_per_kg = 0


# Portfolio summary

print("\n--- AGRIFLOW PORTFOLIO SUMMARY ---")

print(f"Approved suppliers: {approved}")
print(f"Approved quantity: {total_quantity:,} kg")
print(f"Total revenue: R{total_revenue:,.2f}")
print(f"Total cost: R{total_cost:,.2f}")
print(f"Operating surplus: R{total_profit:,.2f}")
print(f"Surplus per kg: R{portfolio_surplus_per_kg:,.2f}")
print(f"Remaining working capital: R{remaining_capital:,.2f}")
