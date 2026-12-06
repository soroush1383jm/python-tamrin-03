#%%
event1 = input("Enter student numbers for event 1: ").split()
event2 = input("Enter student numbers for event 2: ").split()
students1 = {}
students2 = {}

for student in event1:
    students1[student] = True

for student in event2:
    students2[student] = True

set1 = set(students1.keys())
set2 = set(students2.keys())

common = set1 & set2
all_students = set1 | set2

print("\nCommon students:", common)
print("All participants:", all_students)

print("Number of common students:", len(common))
print("Total unique participants:", len(all_students))

# %%
