patterns = ["select", "drop", "insert", "delete",
            "union", "--", ";", "' or", "1=1"]

def scan(text):
    low = text.lower()
    found = []

    for p in patterns:
        if p in low:
            found.append(p)

    return found


user = input("Enter username: ")

found = scan(user)

if found:
    print("BLOCKED: suspicious pattern(s):", found)

elif len(user) == 0:
    print("Input cannot be empty")

else:
    print("Input looks safe")
