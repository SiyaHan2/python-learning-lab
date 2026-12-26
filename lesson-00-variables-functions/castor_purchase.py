def purchase_cost(quantity, price_per_kg):
    # Calculate the total purchase cost based on quantity and price per kg.
    total_cost = quantity * price_per_kg
    return total_cost

def main():
    quantity = float(input("Enter quantity in kg: "))
    price_per_kg = float(input("Enter price per kg in ZAR: "))
    cost = purchase_cost(quantity, price_per_kg)
    print(f"The total purchase cost is: ZAR {cost:,.2f}")

main()
