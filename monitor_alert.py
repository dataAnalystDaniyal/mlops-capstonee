import time
import random
import smtplib
from email.mime.text import MIMEText
import requests

# ---------------- CONFIGURATION ----------------
THRESHOLD = 0.1               # 30% error rate = trigger alert
LOG_FILE = "predictions.log"   # simulated prediction log
ALERT_TYPE = "email"           # choose: "email" or "slack"

# Email settings
SENDER_EMAIL = "daniyal.syd8@gmail.com"
SENDER_PASSWORD = "egys tyov lxyv ubug"  # App password, not your Gmail login
RECEIVER_EMAIL = "daniyal.syd8@gmail.com"

# Slack settings
SLACK_WEBHOOK_URL = "https://hooks.slack.com/services/XXXX/YYYY/ZZZZ"
# Replace above with your Slack webhook

# ---------------- FUNCTIONS ----------------
def simulate_predictions():
    """Simulate predictions and randomly log errors."""
    with open(LOG_FILE, "a") as f:
        for _ in range(20):
            result = "error" if random.random() < 0.2 else "ok"
            f.write(result + "\n")

def send_email_alert(rate):
    """Send alert via email."""
    msg = MIMEText(f"🚨 Alert! Model error rate reached {rate:.2%}. Check the system immediately.")
    msg["Subject"] = "⚠️ MLOps Alert: High Error Rate"
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
    print("📧 Email alert sent successfully!")

def send_slack_alert(rate):
    """Send alert via Slack webhook."""
    message = {"text": f"🚨 *Alert!* Model error rate reached {rate:.2%}. Immediate action required."}
    response = requests.post(SLACK_WEBHOOK_URL, json=message)
    if response.status_code == 200:
        print("💬 Slack alert sent successfully!")
    else:
        print("❌ Failed to send Slack alert:", response.text)

def monitor_predictions():
    """Monitor log and trigger alert when threshold exceeded."""
    while True:
        with open(LOG_FILE, "r") as f:
            lines = f.readlines()

        if not lines:
            print("Waiting for predictions...")
        else:
            error_count = lines.count("error\n")
            error_rate = error_count / len(lines)
            print(f"Current error rate: {error_rate:.2%}")

            if error_rate > THRESHOLD:
                if ALERT_TYPE == "email":
                    send_email_alert(error_rate)
                elif ALERT_TYPE == "slack":
                    send_slack_alert(error_rate)
                break

        time.sleep(5)

# ---------------- MAIN ----------------
if __name__ == "__main__":
    simulate_predictions()
    monitor_predictions()
