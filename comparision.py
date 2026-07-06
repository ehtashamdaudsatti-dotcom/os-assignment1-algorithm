# Comparison of FCFS, SJF and Priority Scheduling

n = int(input("Enter Number of Processes: "))

processes = []

for i in range(n):
    print(f"\nProcess P{i+1}")

    burst = int(input("Enter Burst Time: "))
    priority = int(input("Enter Priority: "))

    processes.append({
        "id": f"P{i+1}",
        "burst": burst,
        "priority": priority
    })


# ---------------- FCFS ----------------

def fcfs(processes):
    time = 0
    total_wait = 0

    print("\nFCFS Order:")

    for p in processes:
        print(p["id"], end=" ")
        total_wait += time
        time += p["burst"]

    avg = total_wait / len(processes)

    print(f"\nAverage Waiting Time = {avg:.2f}")

    return avg


# ---------------- SJF ----------------

def sjf(processes):

    sorted_processes = sorted(processes, key=lambda x: x["burst"])

    time = 0
    total_wait = 0

    print("\nSJF Order:")

    for p in sorted_processes:
        print(p["id"], end=" ")
        total_wait += time
        time += p["burst"]

    avg = total_wait / len(sorted_processes)

    print(f"\nAverage Waiting Time = {avg:.2f}")

    return avg


# ---------------- Priority ----------------

def priority(processes):

    sorted_processes = sorted(processes, key=lambda x: x["priority"])

    time = 0
    total_wait = 0

    print("\nPriority Order:")

    for p in sorted_processes:
        print(p["id"], end=" ")
        total_wait += time
        time += p["burst"]

    avg = total_wait / len(sorted_processes)

    print(f"\nAverage Waiting Time = {avg:.2f}")

    return avg


fcfs_avg = fcfs(processes)

sjf_avg = sjf(processes)

priority_avg = priority(processes)

print("\n==============================")
print("Comparison")
print("==============================")

print(f"FCFS Average Waiting Time     : {fcfs_avg:.2f}")
print(f"SJF Average Waiting Time      : {sjf_avg:.2f}")
print(f"Priority Average Waiting Time : {priority_avg:.2f}")

minimum = min(fcfs_avg, sjf_avg, priority_avg)

print("\nBest Performing Algorithm:")

if minimum == fcfs_avg:
    print("FCFS")

elif minimum == sjf_avg:
    print("Shortest Job First (SJF)")

else:
    print("Priority Scheduling")