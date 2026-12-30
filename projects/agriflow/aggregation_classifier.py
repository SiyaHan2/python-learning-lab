
from decimal import Decimal, InvalidOperation


def main():
    # Collect transaction inputs
    try:
        quantity = Decimal(input("Quantity (kg): "))
        purchase_price = Decimal(input("Supplier purchase price per kg (R): "))
        selling_price = Decimal(input("Buyer selling price per kg (R): "))
        logistics = Decimal(input("Logistics cost (R): "))
        capital_available = Decimal(input("Available working capital (R): "))
    except InvalidOperation:
        print("Enter valid numerical amounts.")
        return

    # Validate financial inputs before calculating
    if not all(value.is_finite() for value in
               (quantity, purchase_price, selling_price, logistics, capital_available)):
        print("All numerical inputs must be finite.")
        return

    if quantity <= 0 or purchase_price < 0 or selling_price < 0 or logistics < 0 or capital_available < 0:
        print("Quantity must be positive and financial inputs cannot be negative.")
        return

    quality_answer = input("Are buyer quality requirements approved? (yes/no): ").strip().lower()
    contamination_answer = input("Was contamination found? (yes/no): ").strip().lower()

    if quality_answer not in ("yes", "no") or contamination_answer not in ("yes", "no"):
        print("Enter yes or no for both quality questions.")
        return

    quality_approved = quality_answer == "yes"
    contamination_found = contamination_answer == "yes"

    # Lecture 0 calculation functions
    supplier_cost = purchase_cost(quantity, purchase_price)
    revenue = sales_revenue(quantity, selling_price)
    transaction_cost = total_cost(supplier_cost, logistics)
    surplus = operating_surplus(revenue, transaction_cost)
    profit_per_kg = surplus / quantity

    # Working capital assessment
    capital_required = transaction_cost
    funding_shortfall = max(Decimal("0"), capital_required - capital_available)

    # Lecture 1 conditional function
    classification = classify_transaction(
        profit_per_kg,
        quality_approved,
        contamination_found,
        capital_required,
        capital_available
    )

    # Display results
    print("\n--- AgriFlow Transaction Assessment ---")
    print(f"Supplier purchase cost: R{supplier_cost:,.2f}")
    print(f"Sales revenue: R{revenue:,.2f}")
    print(f"Logistics cost: R{logistics:,.2f}")
    print(f"Total transaction cost: R{transaction_cost:,.2f}")
    print(f"Operating surplus: R{surplus:,.2f}")
    print(f"Surplus per kg: R{profit_per_kg:,.2f}")
    print(f"Working capital required: R{capital_required:,.2f}")
    print(f"Working capital available: R{capital_available:,.2f}")
    print(f"Funding shortfall: R{funding_shortfall:,.2f}")
    print(f"Classification: {classification}")

    if classification == "Reject":
        if contamination_found:
            print("Reason: Contamination detected. Do not proceed.")
        if not quality_approved:
            print("Reason: Buyer quality requirements are not met.")
        if profit_per_kg < 0:
            print("Reason: Estimated transaction makes a loss.")
    elif classification == "Renegotiate":
        if funding_shortfall > 0:
            print("Action: Resolve the funding shortfall before committing.")
        if profit_per_kg < 2:
            print("Action: Renegotiate prices or costs to reach R2.00/kg.")
    else:
        print("Action: Confirm buyer terms, quality and funding before committing.")


# Lecture 0: Functions and variables
def purchase_cost(quantity, purchase_price):
    return quantity * purchase_price


def sales_revenue(quantity, selling_price):
    return quantity * selling_price


def total_cost(supplier_cost, logistics):
    return supplier_cost + logistics


def operating_surplus(revenue, transaction_cost):
    return revenue - transaction_cost


# Lecture 1: Conditionals
def classify_transaction(
    profit_per_kg,
    quality_approved,
    contamination_found,
    capital_required,
    capital_available
):
    if contamination_found or not quality_approved:
        return "Reject"
    elif profit_per_kg < 0:
        return "Reject"
    elif capital_available < capital_required:
        return "Renegotiate"
    elif profit_per_kg < 2:
        return "Renegotiate"
    elif profit_per_kg < Decimal("3.50"):
        return "Accept"
    else:
        return "High Priority"


if __name__ == "__main__":
    main()
