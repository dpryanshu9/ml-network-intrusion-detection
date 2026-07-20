import pandas as pd

# Path to the data we generated
file_path = "./data/01_raw/Monday-WorkingHours.pcap_ISCX.csv"

print("🔍 Loading dataset...")
df = pd.read_csv(file_path)

# Print structural overview
print("\n📊 Dataset Overview:")
print(f"Total Rows: {df.shape[0]}")
print(f"Total Columns: {df.shape[1]}")

# Inspect the target labels
print("\n🛡️ Traffic Class Distribution:")
print(df[' Label'].value_counts())