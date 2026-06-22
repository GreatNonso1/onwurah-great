#assignment no 10
# Receipt Processor & Smart Tax Calculator

# Shopping Trip 1
receipt1 = [
    ("bread", 2, 500, "food"),
    ("fish", 8, 2000, "food"),
    ("butter", 3, 600, "food"),
    ("toyota", 12, 3000, "car"),
    ("gucci", 13, 1200, "bag")
]

# Shopping Trip 2
receipt2 = [
    ("bread", 1, 500, "food"),
    ("fish", 4, 2000, "food"),
    ("butter", 2, 600, "food"),
    ("toyota", 5, 3000, "car"),
    ("gucci", 6, 1200, "bag")
]

food_categories = ("food",)


# Calculate subtotals
def calculate_subtotals(receipt):
    subtotals = []

    for item, qty, price, category in receipt:
        subtotal = qty * price
        subtotals.append((item, subtotal))

    return subtotals


# Apply 7.5% VAT on non-food items only
def apply_tax(receipt, food_categories):
    tax = 0

    for item, qty, price, category in receipt:
        subtotal = qty * price

        if category not in food_categories:
            tax += subtotal * 0.075

    return tax


# Find expensive items
def find_expensive_items(receipt, threshold=5000):
    expensive_items = []

    for item, qty, price, category in receipt:
        subtotal = qty * price

        if subtotal > threshold:
            expensive_items.append(item)

    return expensive_items


# Generate report
def generate_receipt_report(receipt):

    print("")
    print("RECEIPT")

    total = 0
    category_totals = {}

    for item, qty, price, category in receipt:
        subtotal = qty * price
        total += subtotal

        if category not in category_totals:
            category_totals[category] = 0

        category_totals[category] += subtotal

        print(item, "Qty:", qty,
              "Price:", price,
              "Subtotal:", subtotal)

    tax = apply_tax(receipt, food_categories)

    grand_total = total + tax

    most_expensive_category = max(
        category_totals,
        key=category_totals.get
    )

    unique_categories = len(category_totals)

    print("")
    print("SUMMARY")
    print("Total:", total)
    print("Tax:", tax)
    print("Grand Total:", grand_total)
    print("Most Expensive Category:",
          most_expensive_category)
    print("Unique Categories:",
          unique_categories)
    print("Expensive Items:",
          find_expensive_items(receipt))

    return grand_total


# Main Program
trip1_total = generate_receipt_report(receipt1)
trip2_total = generate_receipt_report(receipt2)

print("")
print("COMPARISON")

if trip1_total > trip2_total:
    print("Trip 1 cost more by",
          trip1_total - trip2_total)

elif trip2_total > trip1_total:
    print("Trip 2 cost more by",
          trip2_total - trip1_total)

else:
    print("Both trips cost the same")