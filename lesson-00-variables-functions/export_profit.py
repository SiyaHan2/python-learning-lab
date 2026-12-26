def calculate_export_profit(quantity, price, exchange_rate, production, packaging, logistics):
    #Calculate the total profit from an export sale.
    revenue_usd = quantity * price
    revenue_zar = revenue_usd * exchange_rate
    total_costs = production + packaging + logistics
    profit = revenue_zar - total_costs
    return profit

quantity = int(input("Enter the quantity of goods sold: "))
price = float(input("Enter selling price in USD: "))
exchange_rate = float(input("Enter the exchange rate: "))
production = float(input("Enter production costs in ZAR: "))
packaging = float(input("Enter packaging cost: "))
logistics = float(input("Enter logistics cost: "))

result = calculate_export_profit(
    quantity,
    price,
    exchange_rate,
    production,
    packaging,
    logistics
)

print(f"Operating surplus: R{result:,.2f}")
