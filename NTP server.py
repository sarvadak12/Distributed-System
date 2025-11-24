import socket
import time

def format_time(t):
    return time.strftime('%H:%M:%S', time.localtime(t))

def server():
   
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('localhost', 12345))  # Bind to localhost and port 12345
    server_socket.listen(1)
    print("Server listening on port 12345...")

    while True:
        conn, addr = server_socket.accept()
        print(f"Connected by {addr}")
        
        
        data = conn.recv(1024).decode()
        t1 = float(data)
        print(f"Server received request at t1: {format_time(t1)}")
        
        
        time.sleep(0.1)
        
        
        t2 = time.time()
        print(f"Server sent response at t2: {format_time(t2)}")
        conn.send(str(t2).encode())
        
        conn.close()
        break  

if __name__ == "__main__":
    server()
