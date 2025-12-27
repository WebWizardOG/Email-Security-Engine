from features import extract_features
from classifier import train, predict

train()

email = input("Paste email content:\n")
features = extract_features(email)
result = predict(features)

print("\n--- Email Security Report ---")
print("Features:", features)
print("Status:", "PHISHING ❌" if result else "SAFE ✅")
