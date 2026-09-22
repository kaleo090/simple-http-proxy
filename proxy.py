import socket
from rich.panel import Panel
from rich import print
def proxy_server():
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
ip = input("ip for running the proxy: ")
port = int(input("port for running the proxy: "))
s.bind((ip, port))
s.listen(10)
conn, addr = s.accept()
client_data = conn.recv(12500000)
request = client_data.decode("utf-8", errors="replace")
print(addr)
print("="*100)
print(Panel(request, title="request HTTP", style="purple"))
print("="*100)
option = input("send the request for the web server? (y/n): ")
if option == "y":
    url = input("url for send the data: ")
    web_port = int(input("port for den the data: "))
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.connect((url, port2))
    server.sendall(client_data)
    server.settimeout(2)
    response = server.recv(12500000)
    data_web = response.decode("utf-8", errors="replace")
    texto = data_web.split("\r\n")
    headers = data_web[0:]
    print(Panel("HTTP response"))
    print("="*100)
    for h in headers:
        print(f"\033[1;95m {h} \033[00m]")
else:
    print("ok, by")

while True:
    proxy_server()
