USERS = {"asha": "py@2026"}
for user, pwd in [("Samad", "sd@2026"), ("Samad", "1234"), ("Arman", "x")]:

    if user in USERS:

        if pwd == USERS[user]:
            print(user, ": Welcome!")
        else:
            print(user, ": Wrong password")
    else:
        print(user, ": Unknown user")