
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
    if len(basket) == 0 :
        return "Basket is empty"
    total = 0

    for item in basket:
        total += item["price"]
    
    receipt = ""

    for item in basket:
        name = item["name"]
        price = item["price"]

        if price == 0:
            receipt += f"{name} - Free" + chr(10)
        else:
            receipt += f"{name} - £{price:.2f}" + chr(10)

    receipt = receipt + f"Total: £{total:.2f}" #Remember money need to be 2dp

    return receipt
    


if __name__ == "__main__":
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