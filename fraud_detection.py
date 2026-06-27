transactions = [
    {"amount": 100, "type": "Normal"},
    {"amount": 5000, "type": "Fraud"},
    {"amount": 200, "type": "Normal"},
    {"amount": 7000, "type": "Fraud"}
]

def detect_fraud(amount):
    if amount > 3000:
        return "Fraud"
    else:
        return "Normal"

correct = 0

for t in transactions:
    predicted = detect_fraud(t["amount"])
    actual = t["type"]
    
    print(t["amount"], "→ Predicted:", predicted, "| Actual:", actual)
    
    if predicted == actual:
        correct += 1

accuracy = (correct / len(transactions)) * 100

print("Accuracy:", accuracy, "%")