# Non-Preemptive Shortest Job First (SJF)

n = int(input("Enter Number of Processes: "))

processes = []

for i in range(n):
    pid = input(f"\nEnter Process ID {i+1}: ")
    burst = int(input("Enter Burst Time: "))

    processes.append({
        "pid": pid,
        "burst": burst
    })

# Sort by Burst Time
processes.sort(key=lambda x: x["burst"])

current_time = 0
total_waiting = 0

print("\nExecution Order:")

for process in processes:
    process["waiting"] = current_time
    current_time += process["burst"]

    total_waiting += process["waiting"]

    print(process["pid"], end=" ")

average_waiting = total_waiting / n

print("\n")

print("---------------------------------------------")
print("Process\tBurst Time\tWaiting Time")
print("---------------------------------------------")

for process in processes:
    print(f"{process['pid']}\t{process['burst']}\t\t{process['waiting']}")

print("---------------------------------------------")
print(f"Average Waiting Time = {average_waiting:.2f}")