# FCFS Scheduling Algorithm

n = int(input("Enter Number of Processes: "))

arrival = []
burst = []
completion = []
turnaround = []
waiting = []

for i in range(n):
    print(f"\nProcess P{i+1}")
    at = int(input("Enter Arrival Time: "))
    bt = int(input("Enter Burst Time: "))

    arrival.append(at)
    burst.append(bt)

# Completion Time Calculation
completion.append(arrival[0] + burst[0])

for i in range(1, n):
    if completion[i - 1] < arrival[i]:
        completion.append(arrival[i] + burst[i])
    else:
        completion.append(completion[i - 1] + burst[i])

# Turnaround Time and Waiting Time
total_waiting = 0

for i in range(n):
    tat = completion[i] - arrival[i]
    wt = tat - burst[i]

    turnaround.append(tat)
    waiting.append(wt)

    total_waiting += wt

average_waiting = total_waiting / n

# Display Result
print("\n---------------------------------------------------------------")
print("Process\tAT\tBT\tCT\tTAT\tWT")
print("---------------------------------------------------------------")

for i in range(n):
    print(f"P{i+1}\t{arrival[i]}\t{burst[i]}\t{completion[i]}\t{turnaround[i]}\t{waiting[i]}")

print("---------------------------------------------------------------")
print(f"Average Waiting Time = {average_waiting:.2f}")