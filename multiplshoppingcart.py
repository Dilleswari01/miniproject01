category = {
    "electronics": {
        "laptop": ("HP", 1500, "512GB"),
        "cellphones": ("iPhone 16", 900, "128GB"),
    },

    "cosmetics": {
        "suncream": ("Cetaphil", 12, "50ml"),
        "lipstick": ("Maybelline", 15, "30ml"),
    },

    "groceries": {
        "spinach": ("Organic Spinach", 5, "250 gram"),
        "apple": ("Organic Apple", 8, "500 gram"),
        "rice": ("Basmati Rice", 19, "10 kg"),
    }
}

cart = {}
grand_total = 0

while True:

    print("\n----- Categories -----")
    for cat in category:
        print(cat)

    selected_category = input("\nEnter category: ").lower()

    if selected_category not in category:
        print("Category not found.")
        continue

    print("\n----- Products -----")

    for product, details in category[selected_category].items():

        print(
            product,
            "- Price:", details[1],
            "- Size:", details[2]
        )

    selected_product = input("\nEnter product: ").lower()

    if selected_product not in category[selected_category]:
        print("Product not found.")
        continue

    try:

        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter numbers only.")
        continue

    details = category[selected_category][selected_product]

    name = details[0]
    price = details[1]

    total = price * quantity

    # Duplicate product check

    if name in cart:

        old_quantity = cart[name][0]
        old_total = cart[name][1]

        new_quantity = old_quantity + quantity
        new_total = old_total + total

        cart[name] = (new_quantity, new_total)

    else:

        cart[name] = (quantity, total)

    grand_total = grand_total + total

    choice = input(
        "\nDo you want to continue shopping? (y/n): "
    ).lower()

    if choice != "y":
        break


print("\n----- Final Bill -----")

if len(cart) == 0:

    print("Your cart is empty.")

else:

    print("Product\tQuantity\tTotal")

    for product, values in cart.items():

        quantity = values[0]
        total = values[1]

        print(product,"\t",quantity,"\t\t",total)

    print("\nGrand Total =", grand_total)

print("\nThank you!")