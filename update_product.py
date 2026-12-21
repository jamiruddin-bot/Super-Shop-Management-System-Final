from product import DEFAULT_MESSAGE, find_product, get_product_identity


# FUNCTION: Update product price
def update_price():
    product_id = input("Enter product ID: ").strip()
    product = find_product(product_id)

    if product is None:
        print(DEFAULT_MESSAGE)
        return

    try:
        price = float(input("Enter New price (0-100): "))

        if not 0 <= price <= 100:
            print("price must be between 0 and 100.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    product["price"] = price
    print("price updated successfully!")
