from product import DEFAULT_MESSAGE, find_product, get_product_identity, product_dic


# FUNCTION: Add a new product
def add_product():
    print("\n--- Add New Product ---")
    product_id = input("Enter Product ID: ").strip()

    if not product_id:
        print("product ID cannot be empty.")
        return
    if find_product(product_id) is not None:
        print("This product ID already exists!")
        return

    name = input("Enter Name: ").strip()
    category = input("Enter category: ").strip()

    try:
        discount = int(input("Enter discount: "))
        price = float(input("Enter price (0-100): "))

        if discount <= 0 or not 0 <= price <= 100:
            print("Invalid discount or price.")
            return

    except ValueError:
        print("Please enter valid numeric values.")
        return

    # DICTIONARY: Store one product's information
    product = {
        "id": product_id,
        "name": name,
        "discount": discount,
        "category": category,
        "price": price,
    }

    # LIST: Add the dictionary to the list
    product_dic.append(product)

    print("product added successfully!")
