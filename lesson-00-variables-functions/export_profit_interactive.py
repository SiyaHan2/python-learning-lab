def calculate_export_profit(quantity, price, exchange_rate, production, packaging, logistics):
    revenue_usd = quantity * price
    revenue_zar = revenue_usd * exchange_rate
    total_costs = production + packaging + logistics
    profit = revenue_zar - total_costs
    return profit


def main():
        quantity = int(input("Enter order quantity in kg: "))
        price = float(input("Enter price per kg in USD: "))
        exchange_rate = float(input("Enter exchange rate: "))
        production = float(input("Enter production costs in ZAR: "))
        packaging = float(input("Enter packaging cost in ZAR: "))
        logistics = float(input("Enter logistics cost in ZAR: "))
        result = calculate_export_profit(
            quantity,
            price,
            exchange_rate,
            production,
            packaging,
            logistics
        )
        print(f"The export profit is: ZAR {result:,.2f}")


main()        