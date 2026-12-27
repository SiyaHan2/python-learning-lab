def main():
    print("Gowi Holdings - AgriFlow V0.1")
    
    quantity = float(input("Quantity in kg: "))
    purchase_price = float(input("Purchase price per kg: R"))
    selling_price = float(input("Selling price per kg: R"))
    logistics = float(input("Logistics cost: R"))
    
    purchase = purchase_cost(quantity, purchase_price)
    revenue = sales_revenue(quantity, selling_price)
    costs = total_cost(purchase, logistics)
    surplus = operating_surplus(revenue, costs)
    surplus_per_kg = surplus / quantity
    
    print("\n--- Aggregation Summary ---")
    print(f"Supplier purchase cost: R{purchase:,.2f}")
    print(f"Sales revenue: R{revenue:,.2f}")
    print(f"Logistics cost: R{logistics:,.2f}")
    print(f"Total transaction cost: R{costs:,.2f}")
    print(f"Operating surplus: R{surplus:,.2f}")
    print(f"Surplus per kg: R{surplus_per_kg:,.2f}")

def purchase_cost(quantity, purchase_price):
    return quantity * purchase_price
def sales_revenue(quantity, selling_price):
    return quantity * selling_price
def total_cost(purchase, logistics):
    return purchase + logistics
def operating_surplus(revenue, cost):
    return revenue - cost

main()
