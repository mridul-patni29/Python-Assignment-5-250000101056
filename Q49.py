import os
with open("report.txt", "w") as f:
    f.write("Quarterly report\nAll targets achieved.\n")
os.rename("report.txt", "final_report.txt")
print("Renamed report.txt -> final_report.txt")
with open("final_report.txt") as f:
    print(f.read())
