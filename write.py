from datetime import datetime

def update_products(stock_list):
    """Writes current inventory back to products.txt (6 fields)."""
    with open("products.txt", "w") as inventory_file:
        for product_attributes in stock_list.values():
            line = ",".join(product_attributes) + "\n"
            inventory_file.write(line)


def generate_sales_invoice(customer_name, contact_number, purchased_items, bill_amount):
    """
    Creates customer sales invoice .txt file with all required details.
    """
    timestamp = datetime.now()
    filename = f"{customer_name.replace(' ', '')}{contact_number}.txt"

    with open(filename, "w") as receipt_file:
        receipt_file.write("\t\t\t\tMedStore VAT Invoice\n")
        receipt_file.write("\t\tKathmandu | Phone: 98435965601\n")
        receipt_file.write("*" * 120 + "\n")
        receipt_file.write("Customer Details:\n")
        receipt_file.write(f"Name : {customer_name}\n")
        receipt_file.write(f"Contact : {contact_number}\n")
        receipt_file.write(f"Date : {timestamp}\n")
        receipt_file.write("*" * 120 + "\n\n")
        receipt_file.write("Purchase Details:\n")
        receipt_file.write("*" * 120 + "\n")
        receipt_file.write("Item Name\tBrand\tUnit\tQty\tDiscount(Rs)\tTotal(Rs)\n")
        receipt_file.write("*" * 120 + "\n")

        for item in purchased_items:
            receipt_file.write(f"{item[0]}\t{item[1]}\t{item[2]}\t{item[3]}\t{item[4]:.2f}\t\t{item[5]:.2f}\n")

        receipt_file.write("*" * 120 + "\n")
        receipt_file.write(f"Total Amount: Rs{bill_amount:.2f}\n")
    print(f"Sales invoice saved as {filename}")


def generate_restock_invoice(inventory_data, product_id, restock_qty, supplier_name):
    """
    Creates supplier restock note .txt file.
    """
    timestamp = datetime.now()
    item = inventory_data[product_id]
    total_value = restock_qty * int(item[3])   # value based on tablet rate

    filename = f"Restock_{supplier_name.replace(' ', '')}.txt"

    with open(filename, "w") as f:
        f.write("\t\t\t\tMedStore Restock Note\n")
        f.write("\t\tKathmandu | Phone: 98435965601\n")
        f.write("*" * 120 + "\n")
        f.write(f"Supplier : {supplier_name}\n")
        f.write(f"Date     : {timestamp}\n")
        f.write("*" * 120 + "\n\n")
        f.write("Restock Details:\n")
        f.write("*" * 120 + "\n")
        f.write("Product\tBrand\tQty added\tRate/tab\tRate/strip\tTotal Value\n")
        f.write("*" * 120 + "\n")
        f.write(f"{item[0]}\t{item[1]}\t{restock_qty}\t\tRs{item[3]}\t\tRs{item[4]}\t\tRs{total_value}\n")
        f.write("*" * 120 + "\n")
        f.write(f"Total Value: Rs{total_value}\n")
    print(f"Restock note saved as {filename}")
