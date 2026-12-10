import socket, random

s = socket.socket()
s.connect(('192.168.64.2', 5000))

for i in range(30):
    x = int(s.recv(1024).decode())
    x += random.randint(1, 10)
    print(f"Step {i*2+2}: x = {x}")
    s.send(str(x).encode())

print("FINAL x =", x)
