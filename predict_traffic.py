import warnings
warnings.filterwarnings("ignore", category=UserWarning)

import numpy as np
import pickle

print("⚡ Loading pre-trained AI brain instantly...")
# Load the static files instead of the heavy CSV dataset
with open("ids_model.pkl", "rb") as model_file:
    model = pickle.load(model_file)

with open("label_encoder.pkl", "rb") as encoder_file:
    encoder = pickle.load(encoder_file)

print("🤖 AI Firewall Engine is live and defending the network!")

print("\n==================================================")
print("📡  REAL-TIME INTRUSION DETECTION SYSTEM SIMULATOR ")
print("==================================================")
print("Type 'exit' at any time to turn off the firewall.")

while True:
    user_choice = input("\n[Press Enter to capture a live packet, or type 'exit']: ").strip()
    
    if user_choice.lower() == 'exit':
        print("\n👋 Shutting down security engine. Stay safe!")
        break
        
    # Simulate an incoming packet with 14 network features
    mock_packet = [np.random.randint(10, 5000) for _ in range(14)]
    
    # Run the packet through the pre-loaded model
    prediction_id = model.predict([mock_packet])[0]
    prediction_name = encoder.inverse_transform([prediction_id])[0]
    
    # Extract a couple of features to show on the dashboard
    dest_port = mock_packet[0]
    flow_duration = mock_packet[1]
    
    print("-" * 50)
    print(f"📡 Packet Captured -> Target Port: {dest_port} | Flow Duration: {flow_duration}ms")
    
    # Evaluate threat status
    if prediction_name == 'BENIGN':
        print(f"🟢 STATUS: Clean Traffic Logged [{prediction_name}]")
    else:
        print(f"🚨 ALERT: Malicious activity flagged! Threat Type: [{prediction_name}]")
    print("-" * 50)