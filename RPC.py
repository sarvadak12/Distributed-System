#clinet
import socket
s = socket.socket()
s.connect(('127.0.0.1', 12345))

n = int(input("Enter number of elements: "))
arr = []
for i in range(n):
    arr.append(int(input(f"Element {i+1}: ")))

s.send(' '.join([str(x) for x in arr]).encode())
sorted_arr = s.recv(1024).decode()
print("Sorted Array:", sorted_arr)
s.close()


#server
import socket

def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(0, len(arr)-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

s = socket.socket() 
s.bind(('0.0.0.0', 12345))
s.listen(1)
print("Server listening...")

while True:
    conn, addr = s.accept()
    data = conn.recv(1024).decode().split()
    arr = [int(x) for x in data]  # convert manually
    sorted_arr = bubble_sort(arr)
    conn.send(' '.join([str(x) for x in sorted_arr]).encode())
    conn.close()
