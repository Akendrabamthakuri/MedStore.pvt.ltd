def read_products():
    """Reads product data from products.txt (6 columns)."""
    product_catalog = {}
    try:
        with open("products.txt", "r") as inventory_file:
            inventory_lines = inventory_file.readlines()
            item_id = 1
            for entry in inventory_lines:
                entry = entry.strip()
                if entry:
                    fields = entry.split(",")
                    if len(fields) >= 6:
                        product_catalog[item_id] = fields[:6]
                        item_id += 1
    except FileNotFoundError:
        print("Error: The file 'products.txt' was not found.")
    return product_catalog
