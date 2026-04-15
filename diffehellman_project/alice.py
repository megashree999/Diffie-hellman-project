import socket

# Public values
p = 23
g = 5

# Alice's private key
a = 6

# Compute Alice's public value
A = (g ** a) % p

# Create socket
client = socket.socket()
client.connect(('localhost', 6000))

# Send A to Bob
client.send(str(A).encode())
print("Sent A to Bob:", A)

# Receive B from Bob
B = int(client.recv(1024).decode())
print("Received B from Bob:", B)

# Compute shared key
key = (B ** a) % p
print("Alice's Shared Key:", key)

client.close()