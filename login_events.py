def check_login(failed_logins):
    if failed_logins >= 5:
        return "suspicious login activity"
    else:
        return "Normal login activity"


login_events = ["failed" , "success" , "failed" , "failed", "failed" , "failed" , "failed"]
failed_logins = 0

for event in login_events:
    if event == "failed":
        failed_logins += 1

print("failed logins:", failed_logins)      
print(check_login(failed_logins))