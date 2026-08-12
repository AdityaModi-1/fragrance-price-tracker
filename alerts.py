import requests

DISCORD_WEBHOOK_URL = ""

def send_price_alert(cologne_name, current_price, predicted_price=None):
    if not DISCORD_WEBHOOK_URL:
        print("No Discord Webhook URL configured. Skipping alert.")
        return 
    
    message = (
        f"🚨 **PRICE DROP ALERT!** 🚨\n"
        f"**{cologne_name}** is currently on sale!\n"
        f"💵 **Current Price:** ${current_price:.2f}\n"
    )

    if predicted_price:
        message += f"🔮 **AI Forecasted Price:** {predicted_price:.2f}\n"

    message += "🛒 *Check your dashboard to snag the deal!*"

    payload = {
        "content": message
    }

    try:
        response = requests.post(DISCORD_WEBHOOK_URL, json=payload)
        if response.status_code == 204:
            print("✅ Discord alert sent successfully!")
        else:
            print(f"⚠️ Failed to send alert. Status code: {response.status_code}")
    except Exception as e:
        print(f"❌ Error sending Discord alert: {e}")