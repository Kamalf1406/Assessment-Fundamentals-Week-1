"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
"""


def generate_invoice(receipt_string: str) -> str:
    '''Make an invoice for the VAT based on what they bought'''
    receipt_lines = receipt_string.splitlines()
    original_total = 0

    for line in receipt_lines:
        sections = line.split(":")

        if sections[0] == "Total":
            price_parts = sections[1].split("£")
            original_total = float(float(price_parts[1]))

    converted_lines = []
    total_without_vat = 0

    for line in receipt_lines:
        if " - £" in line:
            parts = line.split(" - £")
            item_name = parts[0]
            original_price = float(parts[1])
            new_price = round(original_price * 0.8, 2)

            converted_lines.append(f"{item_name} - £{new_price: .2f}")
            total_without_vat += new_price

    invoice = "VAT RECEIPT" + chr(10) + chr(10)

    for line in converted_lines:
        invoice += line + chr(10)

    if len(converted_lines) > 0:
        invoice += chr(10)

    vat = original_total - total_without_vat

    invoice += f"Total: £{total_without_vat:.2f}" + chr(10)
    invoice += f"VAT: £{vat:.2f}" + chr(10)
    invoice += f"Total including VAT: £{original_total:.2f}"
    return  invoice 


if __name__ == "__main__":
    receipt_string = """Bread x 2 - £3.60
Milk x 1 - £0.80
Butter x 1 - £1.20
Total: £5.60"""
    print(generate_invoice(receipt_string))
