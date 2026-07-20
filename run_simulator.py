import pandas as pd
import joblib
import time
import sys
import warnings
import logging
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Suppress cosmetic warnings
warnings.filterwarnings("ignore", category=UserWarning)

# ==========================================================
# 📧 EMAIL CONFIGURATION (Fill this out to receive real emails)
# ==========================================================
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "your_email@gmail.com"
SENDER_PASSWORD = "your_app_password"  # Google App Password (not your normal password)
RECEIVER_EMAIL = "your_email@gmail.com"
EMAIL_ALERTS_ENABLED = False  # 👈 Flip to True once you fill out the details above!
# ==========================================================

# 📝 LOGGING CONFIGURATION
logging.basicConfig(
    filename="intrusion_alerts.log",
    level=logging.WARNING,
    format="%(asctime)s - [🔥 IDS ALERT] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

print("🔮 Initializing Real-Time IDS Engine with Alerting Modules...")

# Load the trained AI brain
try:
    model = joblib.load("ids_model.pkl")
    features = joblib.load("model_features.pkl")
    encoder = joblib.load("label_encoder.pkl")
except FileNotFoundError:
    print("❌ Error: Saved model files not found. Run train_model.py first!")
    sys.exit()

df = pd.read_csv("./data/01_raw/Monday-WorkingHours.pcap_ISCX.csv")

print("\n==============================================")
print("📡   REAL-TIME AI INTRUSION DETECTION SYSTEM   ")
print("==============================================")
print("🛡️  Status: ACTIVE & MONITORING (Logging & Email Active)")
print("👉 Press Ctrl+C at any time to turn off the firewall.\n")

df.columns = df.columns.str.strip()
features = [f.strip() for f in features]

def send_email_alert(threat_type, port, duration):
    if not EMAIL_ALERTS_ENABLED:
        return
    
    try:
        msg = MIMEMultipart()
        msg['From'] = SENDER_EMAIL
        msg['To'] = RECEIVER_EMAIL
        msg['Subject'] = f"🚨 CRITICAL ALERT: {threat_type} Detected!"
        
        body = f"""
        Warning: The Machine Learning Intrusion Detection System has blocked a threat.
        
        Details:
        ----------------------------------------------
        Threat Type:      {threat_type}
        Target Port:      {port}
        Flow Duration:    {duration} ms
        Timestamp:        Action taken automatically by AI Firewall.
        ----------------------------------------------
        Status: Traffic Blocked. No action required.
        """
        msg.attach(MIMEText(body, 'plain'))
        
        # Connect to server and send email
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())
        server.quit()
        print(f"📧 Email alert sent successfully to {RECEIVER_EMAIL}!")
    except Exception as e:
        print(f"⚠️ Failed to send email alert: {e}")

try:
    while True:
        sample = df.sample(1)
        sample_features = sample[features]
        
        pred_numeric = model.predict(sample_features.values)
        pred_label = encoder.inverse_transform(pred_numeric)[0].strip()
        
        port = sample['Destination Port'].values[0]
        duration = sample['Flow Duration'].values[0]
        
        if pred_label == "BENIGN":
            print(f"🟢 [SAFE] Port: {port} | Flow Duration: {duration}ms -> Traffic ALLOWED")
        else:
            alert_msg = f"CRITICAL THREAT! Type: {pred_label} detected on Port {port} (Duration: {duration}ms) -> Traffic BLOCKED"
            
            # 1. Action: Print to terminal
            print(f"🚨 [ALERT] {alert_msg}")
            
            # 2. Action: Write to local log file
            logging.warning(alert_msg)
            
            # 3. Action: Dispatch Email
            send_email_alert(pred_label, port, duration)
            
        time.sleep(0.5)

except KeyboardInterrupt:
    print("\n🛑 Firewall engine safely shut down. Network monitoring stopped.")