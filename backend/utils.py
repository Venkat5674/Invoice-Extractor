import re

def extract_invoice_fields(text):
    data = {}

    # Invoice Type
    data["invoice_type"] = "Tax Invoice" if "Tax Invoice" in text else "Unknown"

    # Invoice Number
    inv = re.search(r"Invoice\s*Number\s*[:\-]?\s*([A-Z0-9\-]+)", text, re.IGNORECASE)
    data["invoice_number"] = inv.group(1) if inv else "Not Found"

    # Order Number
    order = re.search(r"Order\s*Number\s*[:\-]?\s*([\d\-]+)", text, re.IGNORECASE)
    data["order_number"] = order.group(1) if order else "Not Found"

    # Dates
    date = re.search(r"Invoice\s*Date\s*[:\-]?\s*(\d{2}[./]\d{2}[./]\d{4})", text, re.IGNORECASE)
    data["invoice_date"] = date.group(1) if date else "Not Found"

    order_date = re.search(r"Order\s*Date\s*[:\-]?\s*(\d{2}[./]\d{2}[./]\d{4})", text, re.IGNORECASE)
    data["order_date"] = order_date.group(1) if order_date else "Not Found"

    # Seller GST
    gst = re.search(r"GST\s*Registration\s*No[:\-]?\s*([A-Z0-9]+)", text, re.IGNORECASE)
    data["seller_gst"] = gst.group(1) if gst else "Not Found"

    # PAN
    pan = re.search(r"PAN\s*No[:\-]?\s*([A-Z0-9]+)", text, re.IGNORECASE)
    data["seller_pan"] = pan.group(1) if pan else "Not Found"

    # Addresses
    billing = re.search(r"Billing Address\s*:(.*?)(Shipping Address|GST|Order)", text, re.DOTALL)
    data["billing_address"] = billing.group(1).strip() if billing else "Not Found"

    shipping = re.search(r"Shipping Address\s*:(.*?)(Order Number|Invoice Number)", text, re.DOTALL)
    data["shipping_address"] = shipping.group(1).strip() if shipping else "Not Found"

    # State Codes
    state_codes = re.findall(r"State/UT Code:\s*(\d+)", text)
    data["billing_state_code"] = state_codes[0] if len(state_codes) > 0 else "Not Found"
    data["shipping_state_code"] = state_codes[1] if len(state_codes) > 1 else "Not Found"

    # Place of supply/delivery
    supply = re.search(r"Place of supply:\s*([A-Z]+)", text)
    data["place_of_supply"] = supply.group(1) if supply else "Not Found"

    delivery = re.search(r"Place of delivery:\s*([A-Z]+)", text)
    data["place_of_delivery"] = delivery.group(1) if delivery else "Not Found"

    # Reverse charge
    rc = re.search(r"reverse charge\s*-\s*(\w+)", text, re.IGNORECASE)
    data["reverse_charge"] = rc.group(1) if rc else "Not Found"

    # Amount in words
    words = re.search(r"Amount in Words:\s*(.*)", text)
    data["amount_in_words"] = words.group(1).strip() if words else "Not Found"

    # Total amount
    total = re.search(r"TOTAL[:\s]*[^\d]*(\d+\.\d{2})", text, re.IGNORECASE)
    data["total_amount"] = total.group(1) if total else "Not Found"

    # Seller name (simple heuristic)
    seller = re.search(r"Sold By\s*:\s*(.*)", text)
    data["seller_name"] = seller.group(1).strip() if seller else "Not Found"

    # Seller address (rough extraction)
    seller_addr = re.search(r"Sold By\s*:.*?(Block.*?)(GST|PAN)", text, re.DOTALL)
    data["seller_address"] = seller_addr.group(1).strip() if seller_addr else "Not Found"

    # Default fields
    data["invoice_details"] = "Not Extracted"
    data["seller_info"] = "Not Extracted"
    data["fssai_license"] = "Not Found"
    data["total_tax"] = "Not Found"

    return data

 