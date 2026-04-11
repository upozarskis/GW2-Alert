import requests
import re
import os

WEBHOOK_URL = XXXX
store_url="https://buy.guildwars2.com/en-gb#expansions"
price_limit = 20

def send_disnotification(message):
    requests.post(
        WEBHOOK_URL,
        json={"content": message}
    )

def check_prices():
    response = requests.get(store_url)
    page = response.text
   
    expansions=[
        "Secrest of the Obscure",
        "End of Dragons",
        "Path of Fire & Heart of Thorns"
    ]
    discounts = []
    for expansion in expansions:
        section = page.find(expansion)
        if section != -1:
            snippet = page[section: section +150]
            match = re.search(r"€\s*\d+", snippet)
            if match: 
                price = int(re.search(r"\d+", match.group()).group())
                if price < price_limit:
                    discounts.append((expansion, price))
    return discounts


def main():
    print("Checking GW2 expansion prices...")
    discounts = check_prices()

    if discounts:
        message = "GW2 price discount detected: \n\n"

        for name,price in discounts:
            message += f"{name}: EUR {price}\n"
        send_disnotification(message)

        print("Discount detected -> notification sent")
    else:
        print("No discounts")

if __name__ == "__main__":
    main()