from add_product import add_product
from category import show_category
from delete_product import delete_product
from product import DEFAULT_MESSAGE, find_product, get_product_identity, product_dic
from report import generate_report
from search_product import search_product
from show_product import display_product
from update_product import update_price


# MAIN FUNCTION: Menu-driven program
def main():
    while True:
        print("\n" + "=" * 35)
        print("   Super Shop Management System")
        print("=" * 35)
        print("1. Add Product")
        print("2. Search Product")
        print("3. Update Product")
        print("4. Delete Product")
        print("5. Display All Products")
        print("6. Show Category")
        print("7. Generate Report")
        print("0. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_product()
        elif choice == "2":
            search_product()
        elif choice == "3":
            update_price()
        elif choice == "4":
            delete_product()
        elif choice == "5":
            display_product()
        elif choice == "6":
            show_category()
        elif choice == "7":
            generate_report()
        elif choice == "0":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid option. Please try again.")


# Start the program
if __name__ == "__main__":
    main()
