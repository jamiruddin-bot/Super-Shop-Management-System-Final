from product import DEFAULT_MESSAGE, find_product, get_product_identity, product_dic


# FUNCTION: Generate report
def generate_report():
    if not product_dic:
        print("No records available for the report.")
        return

    total_price = sum(product.get("price", 0) for product in product_dic)

    average_price = total_price / len(product_dic)

    # SET: Count unique category
    category = {
        product["category"] for product in product_dic if product.get("category")
    }

    print("\n========== product REPORT ==========")
    print("Total products:", len(product_dic))
    print("Total category:", len(category))
    print(f"Average price: {average_price:.2f}")

    top_product = max(product_dic, key=lambda product: product.get("price", 0))

    print("Top product:", top_product["name"])
    print("Top price:", top_product["price"])
