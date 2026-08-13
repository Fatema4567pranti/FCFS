
fcfs.py
Page
1
/
1
100%
processes = [['P1' , 3, 5],
             ['P2', 2, 4 ],
             ['P3', 4, 3],
             ['P4', 1, 2],
             ['P5', 5, 3]]

processes. sort(key = lambda x: x[1])

current_time  = 0
total_tat = 0
total_wt = 0

print("PID\t AT\t BT\t ct\t TAT \t Wt \t avg_TAT \t avg_WT")

for pid, at, bt in processes:
    if current_time < at:
        current_time = at

        ct = current_time + bt
        tat = ct - at
        wt = tat - bt



        print(f"{pid}\t {at}\t {bt}\t {ct}\t {tat}\t {wt}")





Displaying fcfs.py.