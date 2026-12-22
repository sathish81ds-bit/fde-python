tickets = [
    {"id": 101, "issue": "chest pain", "age": 67},
    {"id": 102, "issue": "shortness of breath", "age": 72},
    {"id": 103, "issue": "abdominal pain", "age": 55},
    {"id": 104, "issue": "headache", "age": 30},
    {"id": 105, "issue": "billing query", "age": 45},
    {"id": 106, "issue": "fever", "age": 25},
    {"id": 107, "issue": "report download", "age": 80},
]

urgent_keywords = ["chest pain", "shortness of breath", "abdominal pain"]
urgent, normal = [], []

# Loop through tickets and classify them
for ticket in tickets:
    if ticket["issue"] in urgent_keywords:
        urgent.append(ticket)
    else:
        normal.append(ticket)

print(f"Urgent Tickets: {len(urgent)} | Normal Tickets: {len(normal)}\n")

for ticket in urgent:
    print(f"Urgent ticket ID: {ticket['id']} Issue: {ticket['issue']} Age: {ticket['age']}")

for ticket in normal:
    print(f"Normal ticket ID: {ticket['id']} Issue: {ticket['issue']} Age: {ticket['age']}")
