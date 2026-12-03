with open("numbers.txt", "w") as f:
    for i in range(1, 101):
        f.write(str(i) + "\n")
with open("numbers.txt") as f:
    nums = f.read().split()
print("Numbers stored:", len(nums))
print("First 5:", nums[:5], " Last 5:", nums[-5:])
