import numpy as np

schedule = np.array([
    ["Employee Name", "Monday", "Wednesday", "Friday"],
    ["Xiao", "Morning", "Evening", "Off"],
    ["James", "Evening", "Morning", "Night"],
    ["Rose", "Night", "Off", "Morning"]
])

monday_idx = np.where(schedule[0] == "Monday")[0][0]
wednesday_idx = np.where(schedule[0] == "Wednesday")[0][0]
friday_idx = np.where(schedule[0] == "Friday")[0][0]

xiao_idx = np.where(schedule[:, 0] == "Xiao")[0][0]
james_idx = np.where(schedule[:, 0] == "James")[0][0]
rose_idx = np.where(schedule[:, 0] == "Rose")[0][0]

xiao_friday = schedule[xiao_idx, friday_idx]
print(f"Xiao is {xiao_friday.lower()} on Friday")

rose_monday = schedule[rose_idx, monday_idx]
print(f"Rose's shift on Monday is in the {rose_monday}")

schedule[james_idx, wednesday_idx] = "Off"

print("\nUpdated Schedule:")
print(schedule)



