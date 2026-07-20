import scapy.all as scapy
import pandas as pd
import numpy as np
import joblib
import sys
import warnings

# Suppress cosmetic scikit-learn warnings
warnings.filterwarnings("ignore", category=UserWarning)

print("🔮 Loading AI Brain blueprints...")

# 1. Load the trained AI model and feature map
try:
    model = joblib.load("ids_model.pkl")
    features = joblib.load("model_features.pkl")
    encoder = joblib.load("label_encoder.pkl")
except FileNotFoundError:
    print("❌ Error: Trained model files not found. Please run train_model.py first!")
    sys.exit()

print("\n==============================================")
print("🚀      LIVE AI INTRUSION DETECTION SYSTEM      ")
print("==============================================")
print("🛡️  Status: ACTIVE & SNIFFING REAL TRAFFIC")
print("👉 Press Ctrl+C at any time to halt the firewall.\n")

def analyze_live_packet(packet):
    # Only process IP packets (ignore empty layer data)
    if packet.haslayer(scapy.IP):
        ip_layer = packet[scapy.IP]
        protocol = ip_layer.proto
        packet_len = len(packet)
        dest_port = 0
        
        # Determine the port based on the protocol layer
        if packet.haslayer(scapy.TCP):
            dest_port = packet[scapy.TCP].dport
        elif packet.haslayer(scapy.UDP):
            dest_port = packet[scapy.UDP].dport

        # 2. Build the exact feature structure the AI model expects
        # Initialize all trained features to 0, then map the live values we just captured
        live_features = {feat: 0 for feat in features}
        
        if 'Destination Port' in live_features:
            live_features['Destination Port'] = dest_port
        if 'Protocol' in live_features:
            live_features['Protocol'] = protocol
        if 'Total Length of Fwd Packets' in live_features:
            live_features['Total Length of Fwd Packets'] = packet_len

        # Convert to DataFrame matching the training structure
        df_packet = pd.DataFrame([live_features])

        # 3. AI Prediction
        pred_numeric = model.predict(df_packet.values)
        pred_label = encoder.inverse_transform(pred_numeric)[0].strip()

        # 4. Display Results
        if pred_label == "BENIGN":
            print(f"🟢 [LIVE - ALLOWED] Port: {dest_port} | Protocol: {protocol} | Size: {packet_len} bytes")
        else:
            print(f"🚨 [LIVE - BLOCKED] CRITICAL THREAT! Type: {pred_label} detected on Port {dest_port}!")

try:
    # Kick off Scapy sniffer on the default network interface
    # store=False keeps memory clear by dumping packets immediately after analysis
    scapy.sniff(prn=analyze_live_packet, store=False)

except KeyboardInterrupt:
    print("\n🛑 Live AI Firewall safely shut down. Monitoring stopped.")
except PermissionError:
    print("\n❌ Admin rights required! Right-click VS Code/PowerShell and select 'Run as Administrator'.")