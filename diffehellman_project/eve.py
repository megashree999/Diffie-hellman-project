import socket

# Public values
p = 23
g = 5

# Eve's private keys
e1 = 3  # with Alice
e2 = 7  # with Bob

# Create socket to act as server for Alice
eve_server = socket.socket()
eve_server.bind(('localhost', 6000))  # different port
eve_server.listen(1)

print("Eve waiting for Alice...")

conn_alice, addr = eve_server.accept()
print("Connected with Alice")

# Connect to Bob
eve_client = socket.socket()
eve_client.connect(('localhost', 5000))
print("Connected with Bob")

# Receive A from Alice
A = int(conn_alice.recv(1024).decode())
print("Intercepted A from Alice:", A)

# Eve sends fake value to Bob
E1 = (g ** e2) % p
eve_client.send(str(E1).encode())
print("Sent fake A to Bob:", E1)

# Receive B from Bob
B = int(eve_client.recv(1024).decode())
print("Intercepted B from Bob:", B)

# Eve sends fake value to Alice
E2 = (g ** e1) % p
conn_alice.send(str(E2).encode())
print("Sent fake B to Alice:", E2)

# Compute keys
key_with_alice = (A ** e1) % p
key_with_bob = (B ** e2) % p

print("Eve's key with Alice:", key_with_alice)
print("Eve's key with Bob:", key_with_bob)

conn_alice.close()
eve_client.close()