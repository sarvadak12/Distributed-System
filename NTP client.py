import socket
import time

def format_time(t):
    return time.strftime('%H:%M:%S', time.localtime(t))

def client():

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 12345))
    
    t0 = time.time()
    print(f"Client sent request at t0: {format_time(t0)}")
    
    # Simulate network delay (optional, can be removed)
    time.sleep(0.1)
    
    # Send t1 to server
    t1 = time.time()
    client_socket.send(str(t1).encode())
    
    
    data = client_socket.recv(1024).decode()
    t2 = float(data)
    
    # Simulate network delay for receiving response (optional, can be removed)
    time.sleep(0.1)
    
    # Get t3 (client receives response)
    t3 = time.time()
    print(f"Client received response at t3: {format_time(t3)}")
    
    # Calculate offset and delay
    offset = ((t1 - t0) + (t2 - t3)) / 2
    delay = (t3 - t0) - (t2 - t1)
    print(f"\nCalculated offset: {offset:.6f} seconds")
    print(f"Calculated delay: {delay:.6f} seconds")

    # Adjust client time
    adjusted_time = t3 + offset
    print(f"Adjusted client time should be: {format_time(adjusted_time)}")
    
    client_socket.close()

if __name__ == "__main__":
    client()
