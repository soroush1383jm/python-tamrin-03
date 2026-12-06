#%%
event1 = {
    "Ali": {"Python": 18, "Math": 16},
    "Reza": {"Java": 17, "English": 15},
    "Sara": {"Python": 20, "Database": 19}}

event2 = {
    "Sara": {"Python": 20, "Database": 19},
    "Mohammad": {"C#": 18, "Math": 17},
    "Ali": {"Python": 18, "Math": 16}}

common_students = event1.keys() & event2.keys()

all_students = event1.keys() | event2.keys()

print("Common students:")

for name in common_students:
    print(name, event1[name])

print("\nAll students:")

for name in all_students:
    print(name)

print("\nNumber of common students:", len(common_students))
print("Total students:", len(all_students))

# %%
