# Operating System Scheduling Algorithms (Python)

## Project Overview

This project contains the implementation of five CPU Scheduling Algorithms in Python. The programs simulate different scheduling techniques used by an Operating System to manage CPU execution of processes.

Each algorithm accepts user input, performs scheduling, and calculates the required performance metrics such as Waiting Time, Turnaround Time, Completion Time, and Average Waiting Time.

---

## Algorithms Implemented

### 1. First Come First Serve (FCFS)

- Processes are executed in the order they arrive.
- Calculates:
  - Completion Time (CT)
  - Turnaround Time (TAT)
  - Waiting Time (WT)
  - Average Waiting Time

---

### 2. Shortest Job First (SJF) - Non Preemptive

- Selects the process with the smallest Burst Time.
- Displays:
  - Execution Order
  - Waiting Time
  - Average Waiting Time

---

### 3. Priority Scheduling - Non Preemptive

- Executes the process with the highest priority.
- Lower priority number means higher priority.
- Calculates:
  - Waiting Time
  - Turnaround Time
  - Average Waiting Time

---

### 4. Round Robin Scheduling

- Uses Time Quantum to share CPU fairly among processes.
- Calculates:
  - Waiting Time
  - Turnaround Time
  - Average Waiting Time

---

### 5. Comparison of Scheduling Algorithms

Compares:

- FCFS
- SJF
- Priority Scheduling

Displays:

- Average Waiting Time of each algorithm
- Best Performing Algorithm

---

## Technologies Used

- Python 3
- Visual Studio Code

---

## Project Structure

```
OS-Assignment/
│
├── Q1_FCFS.py
├── Q2_SJF.py
├── Q3_Priority.py
├── Q4_RoundRobin.py
├── Q5_Comparison.py
└── README.md
```

---

## How to Run

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/OS-Assignment.git
```

### Open Project

```bash
cd OS-Assignment
```

### Run Any Program

Example:

```bash
python Q1_FCFS.py
```

Similarly,

```bash
python Q2_SJF.py
python Q3_Priority.py
python Q4_RoundRobin.py
python Q5_Comparison.py
```

---

## Learning Outcomes

This project demonstrates:

- CPU Scheduling Concepts
- FCFS Algorithm
- Shortest Job First (SJF)
- Priority Scheduling
- Round Robin Scheduling
- Waiting Time Calculation
- Turnaround Time Calculation
- Completion Time Calculation
- Average Waiting Time Comparison
- Basic Python Programming
# Program Outputs

## Q1 - FCFS Output

![FCFS Output](screenshots/fcfs_output.png)

---

## Q2 - SJF Output

![SJF Output](screenshots/sjf_output.png)

---

## Q3 - Priority Output

![Priority Output](screenshots/priority_output.png)

---

## Q4 - Round Robin Output

![Round Robin Output](screenshots/roundrobin_output.png)

---

## Q5 - Comparison Output

![Comparison Output](screenshots/comparison_output.png)