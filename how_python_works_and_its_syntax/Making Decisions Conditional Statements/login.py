USERS = {"asha": "py@2026"}
for user, pwd in [("asha", "py@2026"), ("asha", "1234"), ("ravi", "x")]:

    if user in USERS:

        if pwd == USERS[user]:
            print(user, ": Welcome!")
        else:
            print(user, ": Wrong password")
    else:
        print(user, ": Unknown user")