
import pandas as pd

n = int(input("Enter n: "))

data = []

for i in range(n):
    name, marks, attendance = input().split()
    data.append([name, int(marks), float(attendance)])

df = pd.DataFrame(data, columns=["Name", "Marks", "Attendance"])

eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))

print("Total Eligible Students:", len(eligible))
