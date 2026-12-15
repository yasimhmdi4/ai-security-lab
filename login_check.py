def check_login(failed_logins):
    if failed_logins >= 5:
        return "Suspicious login activity"
    else:
        return "Normal login activity"


failed_logins = int(input("How many failed logins?"))
result = check_login(failed_logins)
print(result)