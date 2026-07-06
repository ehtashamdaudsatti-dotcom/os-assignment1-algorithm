# Round Robin Scheduling

n = int(input("Enter Number of Processes: "))

burst = []
remaining = []
waiting = [0] * n
turnaround = [0] * n

for i in range(n):
    bt = int(input(f"Enter Burst Time of P{i+1}: "))
    burst.append(bt)
    remaining.append(bt)

quantum = int(input("\nEnter Time Quantum: "))

time = 0

while True:
    done = True

    for i in range(n):

        if remaining[i] > 0:

            done = False

            if remaining[i] > quantum:

                time += quantum
                remaining[i] -= quantum

            else:

                time += remaining[i]

                waiting[i] = time - burst[i]

                remaining[i] = 0

    if done:
        break

for i in range(n):
    turnaround[i] = waiting[i] + burst[i]

avg_waiting = sum(waiting) / n
avg_turnaround = sum(turnaround) / n

print("\n-----------------------------------------------")
print("Process\tBurst\tWaiting\tTurnaround")
print("-----------------------------------------------")

for i in range(n):
    print(f"P{i+1}\t{burst[i]}\t{waiting[i]}\t{turnaround[i]}")

print("-----------------------------------------------")
print(f"Average Waiting Time = {avg_waiting:.2f}")
print(f"Average Turnaround Time = {avg_turnaround:.2f}")s