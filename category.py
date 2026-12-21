from product import (
    DEFAULT_MESSdiscount,
    find_product,
    get_product_identity,
    product_dic,
)


# FUNCTION + SET: Show unique category
def show_category():
    if not product_dic:
        print("No category available.")
        return

    # SET: Automatically removes duplicates
    category = {
        product["category"] for product in product_dic if product.get("category")
    }

    print("\n Unique category:")

    for item in sorted(category):
        print("-", item)
