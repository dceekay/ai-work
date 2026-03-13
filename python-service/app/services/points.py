from datetime import datetime
import math

def calculate_points(receipt):
    points = 0

    # 1. One point for every alphanumeric character in retailer name
    points += sum(c.isalnum() for c in receipt.retailer)

    # 2. 50 points if total is a round dollar amount
    if float(receipt.total).is_integer():
        points += 50

    # 3. 25 points if total is multiple of 0.25
    if float(receipt.total) % 0.25 == 0:
        points += 25

    # 4. 5 points for every two items
    points += (len(receipt.items) // 2) * 5

    # 5. Item description rule
    for item in receipt.items:
        desc = item.shortDescription.strip()
        if len(desc) % 3 == 0:
            points += math.ceil(float(item.price) * 0.2)

    # 6. 6 points if purchase day is odd
    purchase_day = int(receipt.purchaseDate.split("-")[2])
    if purchase_day % 2 == 1:
        points += 6

    # 7. 10 points if purchase time between 2pm and 4pm
    purchase_time = datetime.strptime(receipt.purchaseTime, "%H:%M")
    if purchase_time.hour == 14 or purchase_time.hour == 15:
        points += 10

    return points