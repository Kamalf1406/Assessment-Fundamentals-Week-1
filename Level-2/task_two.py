"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
The only variable you are allowed to use in the global scope is the basket below.
"""

basket = []


def add_to_basket(item: dict) -> list:
    basket.append(item)
    return basket


def generate_receipt(basket: list) -> str:
    ''' Return the receipt showing each item and total amount '''
    if len(basket) == 0:
        return "Basket is empty"

    grouped_items= []    

    for item in basket:
        found = False


        for group in grouped_items:
            if item["name"] == group["name"] and item["price"] == group["price"]:
                group["quantity"] += 1
                found = True
                break
        if not found:
            grouped_items.append({
                "name": item["name"],
                "price": item["price"],
                "quantity": 1
            })

    total = 0
    receipt = ""

    for group in grouped_items:
        name = group["name"]
        price = group["price"]
        quantity = group["quantity"]

        group_total = price * quantity
        total+= group_total

        receipt += f"{name} x {quantity} - £{group_total:.2f}"
        receipt += chr(10) #Use Character function by 10 spaces so that new item can be printed on the next Line

    receipt += f"Total: £{total:.2f}"

    return receipt






if __name__ == "__main__":
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Milk",
        "price": 0.80
    })
    add_to_basket({
        "name": "Butter",
        "price": 1.20
    })
    print(generate_receipt(basket))
