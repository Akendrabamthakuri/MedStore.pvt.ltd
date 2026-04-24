from read import read_products
from write import update_products, generate_sales_invoice, generate_restock_invoice
from operations import calculate_transaction, restock_product
from datetime import datetime

# Show initial system greeting
print("\n\n")
print("\t\t\t\tMedStore Wholesale Pvt. Ltd.")
print("\t\t\tKathmandu | Contact: 98435965601")
print("\n" + "*"*110)
print("\t\tAccess granted to MedStore Admin Console. Start your operations!")
print("*"*110 + "\n")

# Retrieve product inventory
product_stock = read_products()

# Core loop
system_active = True
while system_active:

    # ===== DISPLAY TABLE =====
    print("="*110)
    print(f"{'ID':<5}{'Name':<25}{'Brand':<20}{'Stock':<10}{'Rate/tab':<12}{'Rate/strip':<12}{'Tabs/strip':<10}")
    print("="*110)

    for stock_id, stock_details in product_stock.items():
        print(f"{stock_id:<5}{stock_details[0]:<25}{stock_details[1]:<20}"
              f"{stock_details[2]:<10}{stock_details[3]:<12}"
              f"{stock_details[4]:<12}{stock_details[5]:<10}")

    print("="*110)
    print("\nChoose an operation:")
    print("1. Sell items")
    print("2. Restock items")
    print("3. Exit\n")

    # ===== MENU INPUT =====
    while True:
        try:
            admin_choice = int(input("Choose an option: "))
            break
        except ValueError:
            print("Invalid input. Enter 1, 2, or 3.")

    # ================= SALE =================
    if admin_choice == 1:
        print("\nEnter customer details:")
        buyer_name = input("Name: ")
        buyer_contact = input("Phone: ")

        sale_items = []
        sale_subtotal = 0
        buying_more = True

        while buying_more:
            print("\nAvailable Products:")
            print("-"*110)
            print(f"{'ID':<5}{'Name':<25}{'Brand':<20}{'Stock':<10}{'Rate/tab':<12}{'Rate/strip':<12}{'Tabs/strip':<10}")
            print("-"*110)

            for stock_id, stock_details in product_stock.items():
                print(f"{stock_id:<5}{stock_details[0]:<25}{stock_details[1]:<20}"
                      f"{stock_details[2]:<10}{stock_details[3]:<12}"
                      f"{stock_details[4]:<12}{stock_details[5]:<10}")

            print("-"*110)

            # Item ID
            while True:
                try:
                    chosen_item_id = int(input("Enter product ID: "))
                    if chosen_item_id in product_stock:
                        break
                    else:
                        print("Invalid ID.")
                except ValueError:
                    print("Enter a valid number.")

            # Unit type
            while True:
                unit_type = input("Unit (tablet/strip): ").lower()
                if unit_type in ["tablet", "strip"]:
                    break
                print("Invalid input.")

            # Quantity
            while True:
                try:
                    sale_quantity = int(input("Quantity: "))
                    break
                except ValueError:
                    print("Enter a valid number.")

            # Process transaction
            sale_record, sale_cost, discount_amt, error = calculate_transaction(
                chosen_item_id, unit_type, sale_quantity, product_stock)

            while error:
                print("Invalid or insufficient stock.")
                unit_type = input("Unit (tablet/strip): ").lower()
                sale_quantity = int(input("Quantity: "))
                sale_record, sale_cost, discount_amt, error = calculate_transaction(
                    chosen_item_id, unit_type, sale_quantity, product_stock)

            print(f"Added → {sale_record[0]} x {sale_record[3]} ({sale_record[2]})")

            sale_items.append(sale_record)
            sale_subtotal += sale_cost

            buying_more = input("Add more? (y/n): ").lower() in ["y", "yes"]

        # ===== BILL =====
        print("\n--- SALES RECEIPT ---")
        print(f"Customer: {buyer_name}")
        print(f"Phone: {buyer_contact}")
        print(f"Date: {datetime.now()}")
        print("-"*80)
        print(f"{'Item':<20}{'Brand':<15}{'Unit':<10}{'Qty':<5}{'Disc':<10}{'Total':<10}")
        print("-"*80)

        for item in sale_items:
            print(f"{item[0]:<20}{item[1]:<15}{item[2]:<10}{item[3]:<5}{item[4]:<10.2f}{item[5]:<10.2f}")

        print("-"*80)
        print(f"Total: Rs{sale_subtotal:.2f}\n")

        generate_sales_invoice(buyer_name, buyer_contact, sale_items, sale_subtotal)
        update_products(product_stock)

    # ================= RESTOCK =================
    elif admin_choice == 2:
        print("\nRestock Items")

        for stock_id, stock_details in product_stock.items():
            print(f"{stock_id}. {stock_details[0]} (Stock: {stock_details[2]})")

        try:
            restock_item_id = int(input("Enter product ID: "))
        except ValueError:
            print("Invalid input.")
            continue

        if restock_item_id in product_stock:
            supplier = input("Supplier name: ")

            try:
                qty = int(input("Quantity to add: "))
            except ValueError:
                print("Invalid quantity.")
                continue

            new_tab = input("New rate/tab (Enter to skip): ")
            new_strip = input("New rate/strip (Enter to skip): ")

            restock_product(restock_item_id, qty, new_tab, new_strip, product_stock)

            print("Restocked successfully!")

            generate_restock_invoice(product_stock, restock_item_id, qty, supplier)
            update_products(product_stock)

        else:
            print("Invalid ID.")

    # ================= EXIT =================
    elif admin_choice == 3:
        system_active = False
        print("System closed.")

    else:
        print("Invalid choice.")
