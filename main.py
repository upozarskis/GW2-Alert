import requests
import os

WEBHOOK_URL = os.environ["GW2_DIS_KEY"]

if not WEBHOOK_URL:
    raise ValueError("Webhook missing!")
# Steam App IDs for the expansions/games
EXPANSIONS = {
    "Secrets of the Obscure": "2450010",
    "End of Dragons": "2008610",
    "Path of Fire & Heart of Thorns": "1996840",
    "ESO deluxe": "3474740"
}

def send_discord_notification(message):
    # Sends the message to Discord server
    requests.post(
        WEBHOOK_URL,
        json={"content": message}
    )
def check_prices():
    discounts = []
    
    for name, app_id in EXPANSIONS.items():
        # Hits the Steam API for this specific expansion
        url = f"https://store.steampowered.com/api/appdetails?appids={app_id}"
        response = requests.get(url,timeout=20).json()
        
        # Checks if API request was succesful
        if response[str(app_id)]['success']:
            price_info = response[str(app_id)]['data']['price_overview']
            discount_percent = price_info['discount_percent']
            current_price = price_info['final_formatted']
            
            # If the discount is greater than 0, it's on sale
            if discount_percent > 0:
                discounts.append((name, discount_percent, current_price))
                
    return discounts

def main():
    print("Checking GW2 expansion prices via Steam API...")
    discounts = check_prices()

    if discounts:
        message = " **MMORPG Sale** \n\n"

        for name, percent, price in discounts:
            message += f"**{name}** is **{percent}% off**! (Current Price: {price})\n"
            
        print("Discount detected -> Discord notification sent!")
    else:
        print("No discounts currently. Full price.")
        message = "\n\nNotification works"
    
    send_discord_notification(message)

if __name__ == "__main__":
    main()