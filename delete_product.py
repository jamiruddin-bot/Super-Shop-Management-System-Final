from product import DEFAULT_MESSAGE, find_product, get_product_identity, product_dic


# FUNCTION: Delete product
def delete_product():
    product_id = input("Enter Product ID to delete: ").strip()
    product = find_product(product_id)

    if product is None:
        print(DEFAULT_MESSAGE)
        return

    product_dic.remove(product)
    print("product deleted successfully!")
