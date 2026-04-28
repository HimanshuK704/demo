import socket

user = input("Enter target (USER_A / USER_B / USER_C): ")

client = socket.socket()
client.connect(("localhost", 5000))

request = f"ROUTE_SMS {user}"
client.send(request.encode())

response = client.recv(1024).decode()

print("\n[+] Network Response:\n")
print(response)

client.close()