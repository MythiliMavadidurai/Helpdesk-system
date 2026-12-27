"""Load 40 made-up tickets for demo."""
import random
from main import run

ISSUES = ["Printer not working", "Wi-Fi keeps disconnecting", "Email not syncing", "Laptop running slow",
          "Password reset needed", "VPN connection fails", "Software install request", "Monitor flickering",
          "Keyboard keys stuck", "Shared folder access denied"]
PLACES = ["Lab 1", "Lab 2", "Office", "Library"]
PEOPLE = ["Ravi", "Meena", "Arun", "Divya"]

if run("SELECT COUNT(*) AS n FROM tickets")[0][0]["n"]:
    raise SystemExit("Tickets already exist, so nothing was added.")

random.seed(7)
for i in range(40):
    place = PLACES[i // 10]
    status = random.choice(["Open", "In Progress", "Resolved", "Closed"])
    run("INSERT INTO tickets(title,description,priority,status,assignee) VALUES(?,?,?,?,?)",
        (ISSUES[i % 10], f"Reported from {place}", random.choice(["Low", "Medium", "High"]),
         status, "" if status == "Open" else random.choice(PEOPLE)))
print("Added 40 test tickets.")
