def election_ring(n, initiator, dead):
    processes = [i for i in range(n)]
    alive = [p for p in processes if p != dead]

    print(f"All processes: {processes}")
    print(f"Alive processes: {alive}")
    print(f"\nP{dead} is dead!")
    print(f"P{initiator} detected that P{dead} is dead!")
    print(f"Election initiated by P{initiator}.\n")

    message = []
    start_index = alive.index(initiator)

    print("Election message circulating (clockwise):")
    for i in range(len(alive)):
        proc = alive[(start_index + i) % len(alive)]
        message.append(proc)
        next_proc = alive[(start_index + i + 1) % len(alive)]
        if proc == alive[6] and next_proc == alive[0]:
            print("P7 is daed skip!!!")
            print(f"P{proc} sent {message.copy()} to P{next_proc}")
        else:
            print(f"P{proc} sent {message.copy()} to P{next_proc}")

    coordinator = max(alive)
    print(f"\nProcesses in election: {message}")
    print(f"P{coordinator} is elected as the new Coordinator!\n")

    print("Coordinator message circulating (clockwise):")
    coord_index = alive.index(coordinator)
    for i in range(len(alive)):
        proc = alive[(coord_index + i) % len(alive)]
        next_proc = alive[(coord_index + i + 1) % len(alive)]
        if proc == alive[6] and next_proc == alive[0]:
            print(f"Coordinator message: P{proc} sent to P{next_proc} ---> P{dead} is dead, skipped during message passing.")
        else:
            print(f"Coordinator message: P{proc} sent to P{next_proc}")


def ma():
    n = 8
    initiator = 4
    dead = 7

    print(f"Processes named from P0 to P{n-1}")
    print("Initial Coordinator: P7")
    print("P4 sent request to P7 (coordinator)")
    print("P4 waiting for reply............")
    print("No response, hence P7 is dead")
    print(f"P{initiator} is initiator\n")

    election_ring(n, initiator, dead)

ma()


def election_scenario(num_processes, initiator):
    processes = ['idle'] * num_processes

    print(f"\nProcess p{initiator} starts election.")
    processes[initiator] = 'election'

    # Find processes with higher IDs
    higher = [p for p in range(initiator + 1, num_processes)]
    print(f"Process p{initiator} sends ELECTION messages to: " +
          ", ".join(f"p{p}" for p in higher))

    # Special scenario: if p4 starts, p5 and p6 reply with OK
    if initiator == 4 and num_processes >= 7:
        print("Process p5 sends OK to p4.")
        print("Process p6 sends OK to p4.")
        print("Process p4 stops election after receiving OKs.")
        processes[initiator] = 'stopped'

        print("\nProcess p5 starts election.")
        processes[5] = 'election'
        print("Process p6 starts election.")
        processes[6] = 'election'

        print("Process p6 sends OK to p5.")
        print("Process p5 stops election after receiving OK.")
        processes[5] = 'stopped'

        winner = 6
    else:
        if higher:
            for p in higher:
                print(f"Process p{p} sends OK to p{initiator}.")
            print(f"Process p{initiator} stops election after receiving OKs.")
            processes[initiator] = 'stopped'
            winner = max(higher)
        else:
            print(f"No higher process alive. Process p{initiator} becomes coordinator.")
            winner = initiator

    print(f"\nProcess p{winner} wins the election and becomes coordinator.")


def main():
    print("BULLY ALGORITHM")
    n = int(input("Enter number of processes: "))
    print(f"Processes are named p0 to p{n-1}")
    print("p7 IS COORDINATOR")
    print("P4 sent a request to p7 (COORDINATOR)")
    print("waiting.........")
    print("NO REPLY within a specific time limit")
    print("p7 CRASHED.....")
    
    initiator = int(input("Enter the process number which starts the election: "))
    if initiator < 0 or initiator >= n:
        print("Invalid initiator process number!")
        return

    election_scenario(n, initiator)


if __name__ == "__main__":
    main()



























---------------------------------------------------------------------------------------



def election_scenario(num_processes, initiator):
    processes = ['idle'] * num_processes

    print(f"\nProcess p{initiator} starts election.")
    processes[initiator] = 'election'

    # Find processes with higher IDs
    higher = [p for p in range(initiator + 1, num_processes)]
    print(f"Process p{initiator} sends ELECTION messages to: " +
          ", ".join(f"p{p}" for p in higher))

    # Special scenario: if p4 starts, p5 and p6 reply with OK
    if initiator == 4 and num_processes >= 7:
        print("Process p5 sends OK to p4.")
        print("Process p6 sends OK to p4.")
        print("Process p4 stops election after receiving OKs.")
        processes[initiator] = 'stopped'

        print("\nProcess p5 starts election.")
        processes[5] = 'election'
        print("Process p6 starts election.")
        processes[6] = 'election'

        print("Process p6 sends OK to p5.")
        print("Process p5 stops election after receiving OK.")
        processes[5] = 'stopped'

        winner = 6
    else:
        if higher:
            for p in higher:
                print(f"Process p{p} sends OK to p{initiator}.")
            print(f"Process p{initiator} stops election after receiving OKs.")
            processes[initiator] = 'stopped'
            winner = max(higher)
        else:
            print(f"No higher process alive. Process p{initiator} becomes coordinator.")
            winner = initiator

    print(f"\nProcess p{winner} wins the election and becomes coordinator.")


def main():
    print("BULLY ALGORITHM")
    n = int(input("Enter number of processes: "))
    print(f"Processes are named p0 to p{n-1}")
    print("COORDINATOR P7")
    print("P4 sent a request to p7 (COORDINATOR)")
    print("waiting.........")
    print("NO REPLY within a specific time limit")
    print("p7 CRASHED.....")
    
    initiator = int(input("Enter the process number which starts the election: "))
    if initiator < 0 or initiator >= n:
        print("Invalid initiator process number!")
        return

    election_scenario(n, initiator)


if __name__ == "__main__":
    main()
