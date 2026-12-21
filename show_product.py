from product import DEFAULT_MESSAGE, find_product, get_product_identity, products_dic


# FUNCTION: Display all products
def display_product():
    if not products_dic:
        print("No product records available.")
        return

    print("\n========== product LIST ==========")

    for product in products_dic:
        identity = get_product_identity(product)

        print(
            f"ID: {identity[0]} | "
            f"Name: {identity[1]} | "
            f"category: "
            f"{product.get('category', DEFAULT_MESSAGE)} | "
            f"price: {product.get('price', DEFAULT_MESSAGE)}"
        )
