# ==============================
# CPU Scheduling Simulator
# FCFS, SJF (Non-Preemptive), Round Robin
# ==============================

def fcfs(processes):
    print("\n--- FCFS Scheduling ---")
    processes.sort(key=lambda x: x['arrival'])

    time = 0
    gantt = []
    
    for p in processes:
        if time < p['arrival']:
            time = p['arrival']
        p['waiting'] = time - p['arrival']
        time += p['burst']
        p['turnaround'] = p['waiting'] + p['burst']
        gantt.append(p['pid'])

    display_results(processes, gantt)


def sjf(processes):
    print("\n--- SJF Scheduling (Non-Preemptive) ---")
    processes.sort(key=lambda x: (x['arrival'], x['burst']))

    completed = []
    time = 0
    gantt = []

    while processes:
        available = [p for p in processes if p['arrival'] <= time]
        
        if not available:
            time += 1
            continue

        shortest = min(available, key=lambda x: x['burst'])
        processes.remove(shortest)

        shortest['waiting'] = time - shortest['arrival']
        time += shortest['burst']
        shortest['turnaround'] = shortest['waiting'] + shortest['burst']

        completed.append(shortest)
        gantt.append(shortest['pid'])

    display_results(completed, gantt)


def round_robin(processes, quantum):
    print("\n--- Round Robin Scheduling ---")

    time = 0
    queue = []
    gantt = []

    for p in processes:
        p['remaining'] = p['burst']

    processes.sort(key=lambda x: x['arrival'])
    i = 0

    while True:
        while i < len(processes) and processes[i]['arrival'] <= time:
            queue.append(processes[i])
            i += 1

        if not queue:
            if i < len(processes):
                time = processes[i]['arrival']
                continue
            else:
                break

        current = queue.pop(0)
        gantt.append(current['pid'])

        exec_time = min(quantum, current['remaining'])
        time += exec_time
        current['remaining'] -= exec_time

        while i < len(processes) and processes[i]['arrival'] <= time:
            queue.append(processes[i])
            i += 1

        if current['remaining'] > 0:
            queue.append(current)
        else:
            current['turnaround'] = time - current['arrival']
            current['waiting'] = current['turnaround'] - current['burst']

    display_results(processes, gantt)


def display_results(processes, gantt):
    print("\nGantt Chart:")
    for pid in gantt:
        print(f"| {pid} ", end="")
    print("|")

    total_wt = 0
    total_tat = 0

    print("\nProcess\tArrival\tBurst\tWaiting\tTurnaround")
    for p in processes:
        print(f"{p['pid']}\t{p['arrival']}\t{p['burst']}\t{p['waiting']}\t{p['turnaround']}")
        total_wt += p['waiting']
        total_tat += p['turnaround']

    print("\nAverage Waiting Time:", round(total_wt / len(processes), 2))
    print("Average Turnaround Time:", round(total_tat / len(processes), 2))


# ==============================
# Main Program
# ==============================

n = int(input("Enter number of processes: "))
processes = []

for i in range(n):
    pid = f"P{i+1}"
    arrival = int(input(f"Enter arrival time for {pid}: "))
    burst = int(input(f"Enter burst time for {pid}: "))
    processes.append({'pid': pid, 'arrival': arrival, 'burst': burst})

print("\nSelect Scheduling Algorithm:")
print("1. FCFS")
print("2. SJF (Non-Preemptive)")
print("3. Round Robin")

choice = int(input("Enter your choice: "))

if choice == 1:
    fcfs(processes.copy())
elif choice == 2:
    sjf(processes.copy())
elif choice == 3:
    quantum = int(input("Enter Time Quantum: "))
    round_robin(processes.copy(), quantum)
else:
    print("Invalid Choice!")