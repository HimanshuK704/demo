import socket
import random
from datetime import datetime

# Simulated network database (like HLR/VLR)
users = {
    "USER_A": ["Pune", "Mumbai", "Nashik"],
    "USER_B": ["Delhi", "Noida", "Gurgaon"],
    "USER_C": ["Bangalore", "Chennai", "Hyderabad"]
}

server = socket.socket()
server.bind(("localhost", 5000))
server.listen(1)

print("Telecom Network Ready...")

while True:
    conn, addr = server.accept()
    data = conn.recv(1024).decode()

    parts = data.split()

    if len(parts) == 2 and parts[0] == "ROUTE_SMS":
        user = parts[1]

        if user in users:
            status = random.choice(["ONLINE", "OFFLINE"])
            city = random.choice(users[user])
            tower = f"{city[:2].upper()}-{random.randint(10,99)}-{random.randint(1,9)}"
            time = datetime.now().strftime("%H:%M:%S")

            response = (
                f"[SMSC ROUTING INFO]\n"
                f"User: {user}\n"
                f"Status: {status}\n"
                f"Serving MSC: {city}\n"
                f"Cell Tower: {tower}\n"
                f"Timestamp: {time}"
            )
        else:
            response = "User Not Found"

    else:
        response = "Invalid Request"

    conn.send(response.encode())
    conn.close()