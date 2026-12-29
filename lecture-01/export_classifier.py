
def main():
    export_order_usd = float(input("Order value in USD: "))
    exchange_rate = float(input("Exchange rate: "))
    production_cost = float(input("Production cost: R"))
    packaging_cost = float(input("Packaging cost: R"))
    logistics_cost = float(input("Logistics cost: R"))

    export_order_zar = calculate_revenue(export_order_usd, exchange_rate)
    total_cost = calculate_cost(production_cost, packaging_cost, logistics_cost)
    profit = calculate_profit(export_order_zar, total_cost)
    profit_margin = calculate_margin(profit, export_order_zar)
    classification = classify_transaction(profit_margin)

    print(f"Total Revenue: R{export_order_zar:,.2f}")
    print(f"Total Cost: R{total_cost:,.2f}")
    print(f"Total Profit: R{profit:,.2f}")
    print(f"Profit Margin: {profit_margin:.2f}%")
    print(f"Classification: {classification}")


def calculate_revenue(export_order_usd, exchange_rate):
    return export_order_usd * exchange_rate


def calculate_cost(production_cost, packaging_cost, logistics_cost):
    return production_cost + packaging_cost + logistics_cost


def calculate_profit(revenue, total_cost):
    return revenue - total_cost


def calculate_margin(profit, revenue):
    return (profit / revenue) * 100


def classify_transaction(profit_margin):
    if profit_margin < 0:
        return "Reject"
    elif profit_margin < 10:
        return "Renegotiate"
    elif profit_margin < 20:
        return "Accept"
    else:
        return "High priority"


main()

