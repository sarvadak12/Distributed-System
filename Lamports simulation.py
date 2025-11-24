c1 = [0,6,12,18,24,30,36,42,48,54,60]
c2 = [0,8,16,24,32,40,48,56,64,72,80]
c3 = [0,10,20,30,40,50,60,70,80,90,100]

i = 0
sendClock = 0
receiveClock = 0

def tick():
    global i
    if i < len(c1) - 1:
        i += 1
    else:
        print("No more events ")

def print_clocks():
    print("\nCurrent Clock Values:")
    print(f"P1: {c1}")
    print(f"P2: {c2}")
    print(f"P3: {c3}\n")

def send():
    global sendClock, i
    ch = int(input("Enter sender process (1, 2, or 3): "))
    if ch == 1:
        sendClock = c1[i]
    elif ch == 2:
        sendClock = c2[i]
    elif ch == 3:
        sendClock = c3[i]
    else:
        print("Invalid sender.")
        return
    print(f"Process P{ch} sends a message at time {sendClock}")
    tick()
    return ch

def receive():
    global receiveClock, sendClock, i
    ch = int(input("Enter receiver process (1, 2, or 3): "))
    if ch == 1:
        clock = c1
    elif ch == 2:
        clock = c2
    elif ch == 3:
        clock = c3
    else:
        print("Invalid receiver.")
        return

    if i >= len(clock):
        print("Receiver has no more clock events available.")
        return

    receiveClock = clock[i]
    print(f"Message received at P{ch}, local time {receiveClock}")

    if receiveClock < sendClock:
        adjustment = (sendClock + 1) - receiveClock
        print(f"Adjusting P{ch} clocks by +{adjustment} from index {i} onward...")
        for j in range(i, len(clock)):
            clock[j] += adjustment
        print(f"P{ch} adjusted. New receive time: {clock[i]}")
    else:
        print("Clocks already consistent.")

    tick()

def lamport_simulation():
    global i
    print("Initial Clock Values:")
    print_clocks()

    while True:
        print("1. Tick")
        print("2. Send message")
        print("3. Receive message")
        print("4. Show clock values")
        print("5. Exit")
        ch = int(input("Enter choice: "))
        if ch == 1:
            tick()
            print(f"Tick done. (i = {i})")
        elif ch == 2:
            send()
        elif ch == 3:
            receive()
        elif ch == 4:
            print_clocks()
        elif ch == 5:
            print("Final Clock Values:")
            print_clocks()
            print("Simulation ended.")
            break
        else:
            print("Invalid choice.")

lamport_simulation()
