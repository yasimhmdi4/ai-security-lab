import json


try:
    with open("login_events.json", "r") as file:
        login_events = json.load(file)
except FileNotFoundError:
    raise SystemExit("Error: login_events.json was not found.")
except json.JSONDecodeError:
    raise SystemExit("Error: login_events.json contains invalid JSON.")

failed_logins = 0
successful_logins = 0
failed_by_user = {}
failed_by_ip = {}
successful_by_user = {}
successful_by_ip = {}
alert_threshold = 5
failed_by_user_ip = {}
users_by_ip = {}
alerted_success_after_failures = set()


for event in login_events:
    user_ip = (event["user"], event["ip"])
    if event["status"] == "failed":
        failed_logins += 1
        failed_by_user[event["user"]] = failed_by_user.get(event["user"], 0) + 1
        failed_by_ip[event["ip"]] = failed_by_ip.get(event["ip"], 0) + 1
        failed_by_user_ip[user_ip] = failed_by_user_ip.get(user_ip, 0) + 1
        users_by_ip.setdefault(event["ip"], set()).add(event["user"])
    else:
        successful_logins +=1   
        successful_by_user[event["user"]] = successful_by_user.get(event["user"], 0) + 1
        successful_by_ip[event["ip"]] = successful_by_ip.get(event["ip"], 0) + 1
        failed_count = failed_by_user_ip.get(user_ip, 0)
        if failed_count >= alert_threshold and user_ip not in alerted_success_after_failures:
           print(
            "CRITICAL ALERT: Successful login after",
            failed_count,
            "failed attempts:",
            event["user"],
            event["ip"],

                 )
        alerted_success_after_failures.add(user_ip)
print("Total failed logins:", failed_logins)    
print("Total successful logins:", successful_logins)
print("Failed logins by user:", failed_by_user)  
print("Failed logins by ip:", failed_by_ip)    
print("successful logins by user:", successful_by_user)  
print("successful logins by ip:", successful_by_ip)  

for user , count in failed_by_user.items():
    if count >= alert_threshold:
        print("ALERT: Suspicious user:", user, "failed attempts:", count)

for ip, count in failed_by_ip.items():  
    if count >= alert_threshold:
        print("ALERT: Suspicious ip:", ip, "failed attempts:", count)

for (user, ip), count in failed_by_user_ip.items():
    if count >= alert_threshold:
        print("ALERT: user", user, "from IP", ip, "failed attempts:", count)

for ip, users in users_by_ip.items():
    if len(users) >= 3:
        print("ALERT:IP", ip, "targeted users:", users)        