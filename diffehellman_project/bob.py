import socket

# Public values
p = 23
g = 5

# Bob's private key
b = 15

# Compute Bob's public value
B = (g ** b) % p

# Create socket
server = socket.socket()
server.bind(('localhost', 5000))
server.listen(1)

print("Bob is waiting for connection...")

conn, addr = server.accept()
print("Connected with Alice")

# Receive A from Alice
A = int(conn.recv(1024).decode())
print("Received A from Alice:", A)

# Send B to Alice
conn.send(str(B).encode())
print("Sent B to Alice:", B)

# Compute shared key
key = (A ** b) % p
print("Bob's Shared Key:", key)

conn.close()