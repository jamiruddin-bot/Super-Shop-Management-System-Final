# LIST: Store multiple product records
product_dic = [
    {"id": "S101", "name": "Rahim", "age": 21, "category": "CSE", "price": 85},
    {"id": "S102", "name": "Nadia", "age": 22, "category": "EEE", "price": 92},
    {"id": "S103", "name": "Karim", "age": 21, "category": "CSE", "price": 88},
]

# Fixed message for missing product
DEFAULT_MESSAGE = "product Not Available"


# FUNCTION: Find product by ID
def find_product(product_id):
    for product in product_dic:
        if product["id"].lower() == product_id.lower():
            return product

    return None


# FUNCTION + TUPLE: Return fixed identity information
def get_product_identity(product):
    return (product["id"], product["name"])
