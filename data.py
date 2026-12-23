# file: data.py
DOCS = [
    {"id": "returns", "title": "Return policy", "text":
     "Customers can return an unopened product within 7 days of delivery. "
     "Opened earbuds and headphones cannot be returned for hygiene reasons. "
     "Damaged items must be reported within 48 hours with photos."},
    {"id": "refunds", "title": "Refund timeline", "text":
     "Refunds go back to the original payment method. "
     "Mobile wallet refunds take 3 working days. "
     "Card refunds take 7 to 10 working days."},
    {"id": "warranty", "title": "Warranty", "text":
     "BassPod X2 earbuds have a 6 month warranty. "
     "PowerCell 20K power banks have a 12 month warranty. "
     "Water damage is not covered."},
    {"id": "shipping", "title": "Delivery charges", "text":
     "Delivery inside Dhaka takes 1 to 2 days and costs 60 taka. "
     "Delivery outside Dhaka takes 3 to 5 days and costs 120 taka. "
     "Orders above 3000 taka ship free."},
    {"id": "error-e42", "title": "Error JG-E42", "text":
     "Error JG-E42 on BassPod X2 means the left bud lost pairing. "
     "Put both buds in the case, hold the button for 10 seconds, then pair again."},
    {"id": "error-e24", "title": "Error JG-E24", "text":
     "Error JG-E24 on PowerCell 20K means overheating. "
     "Unplug it and let it cool for 30 minutes before charging again."},
    {"id": "cod", "title": "Cash on delivery", "text":
     "Cash on delivery is available up to 5000 taka. "
     "Larger orders need advance payment."},
    {"id": "security", "title": "Account security", "text":
     "Staff never ask for your OTP, PIN or password. "
     "Change your phone number from the profile page."},
]

ORDERS = {
    "JG-1001": {"customer": "c1", "item": "BassPod X2", "status": "shipped", "total": 2500},
    "JG-1002": {"customer": "c1", "item": "PowerCell 20K", "status": "delivered", "total": 3200},
    "JG-2001": {"customer": "c2", "item": "BassPod X2", "status": "processing", "total": 2500},
}