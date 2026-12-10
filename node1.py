import socket, random

s = socket.socket()
s.bind(('0.0.0.0', 5000))
s.listen(1)
c, _ = s.accept()

x = 0
for i in range(30):
    x += random.randint(1, 10)
    print(f"Step {i*2+1}: x = {x}")
    c.send(str(x).encode())
    x = int(c.recv(1024).decode())

print("FINAL x =", x)
