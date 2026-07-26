import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
ip = input("ip for running the proxy: ")
port = int(input("port for running the proxy: "))

s.bind((ip, port))
s.listen(10)

while True:
  conn, addr = s.accept()
  data = conn.recv(8192)
  s.settimeout(1)
  text = data.decode("utf-8", errors="replace")
  print(addr)
  print("="*80)
  print(text)
  print("="*80)
  option = input("send the request for the web server? (y/n): ")
  if option == "y":
    url = input("url for send the data: ")
    port2 = int(input("port for den the data: ")
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.connect((url, port2))
    server.sendall(data)
    server.settimeout(2)
    response = server.recv(8192)
    print("HTTP response")
    print("="*80)
    print(response)
