def calculate_transaction(selected_item_id, unit_type, requested_quantity, inventory_data):
    """
    Handles sale calculation for tablet or strip with 5% strip discount (2+ strips).
    Updates stock in tablets immediately if valid.
    """
    item = inventory_data[selected_item_id]
    name = item[0]
    brand = item[1]
    stock_tabs = int(item[2])
    rate_tab = int(item[3])
    rate_strip = int(item[4])
    tabs_per_strip = int(item[5])

    is_invalid = False
    transaction_details = []
    transaction_cost = 0.0
    discount_amount = 0.0
    tablets_to_deduct = 0

    if unit_type == "tablet":
        if requested_quantity <= 0 or requested_quantity > stock_tabs:
            is_invalid = True
        else:
            tablets_to_deduct = requested_quantity
            transaction_cost = requested_quantity * rate_tab
    elif unit_type == "strip":
        tablets_needed = requested_quantity * tabs_per_strip
        if requested_quantity <= 0 or tablets_needed > stock_tabs:
            is_invalid = True
        else:
            tablets_to_deduct = tablets_needed
            base_cost = requested_quantity * rate_strip
            if requested_quantity >= 2:
                discount_amount = base_cost * 0.05
                transaction_cost = base_cost - discount_amount
            else:
                transaction_cost = base_cost
    else:
        is_invalid = True

    if not is_invalid:
        # update stock
        inventory_data[selected_item_id][2] = str(stock_tabs - tablets_to_deduct)
        # record: [name, brand, unit_type, qty, discount, final_cost]
        transaction_details = [name, brand, unit_type, requested_quantity, discount_amount, transaction_cost]

    return transaction_details, transaction_cost, discount_amount, is_invalid


def restock_product(item_id, quantity_to_add, new_rate_tab, new_rate_strip, inventory_data):
    """
    Adds stock (in tablets) and optionally updates selling rates.
    """
    current_stock = int(inventory_data[item_id][2])
    inventory_data[item_id][2] = str(current_stock + quantity_to_add)

    if new_rate_tab.strip() != "":
        inventory_data[item_id][3] = new_rate_tab
    if new_rate_strip.strip() != "":
        inventory_data[item_id][4] = new_rate_strip

    return inventory_data
