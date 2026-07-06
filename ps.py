# Priority Scheduling (Non-Preemptive)

n = int(input("Enter Number of Processes: "))

processes = []

for i in range(n):
    print(f"\nProcess {i+1}")

    pid = input("Enter Process ID: ")
    burst = int(input("Enter Burst Time: "))
    priority = int(input("Enter Priority: "))

    processes.append({
        "pid": pid,
        "burst": burst,
        "priority": priority
    })

# Sort by Priority (Lower Number = Higher Priority)
processes.sort(key=lambda x: x["priority"])

current_time = 0
total_waiting = 0
total_turnaround = 0

for process in processes:

    process["waiting"] = current_time

    process["turnaround"] = process["waiting"] + process["burst"]

    current_time += process["burst"]

    total_waiting += process["waiting"]
    total_turnaround += process["turnaround"]

average_waiting = total_waiting / n
average_turnaround = total_turnaround / n

# Display Result

print("\nExecution Order:")

for process in processes:
    print(process["pid"], end=" ")

print("\n")

print("-------------------------------------------------------------")
print("Process\tBurst\tPriority\tWaiting\tTurnaround")
print("-------------------------------------------------------------")

for process in processes:
    print(f"{process['pid']}\t{process['burst']}\t{process['priority']}\t\t{process['waiting']}\t{process['turnaround']}")

print("-------------------------------------------------------------")
print(f"Average Waiting Time = {average_waiting:.2f}")
print(f"Average Turnaround Time = {average_turnaround:.2f}")