login_events = [
    {"user": "yasi", "ip": "192.168.1.10", "status": "failed"},
    {"user": "yasi", "ip": "192.168.1.10", "status": "failed"},
    {"user": "sara", "ip": "192.168.1.20", "status": "success"},
    {"user": "yasi", "ip": "192.168.1.10", "status": "failed"},
    {"user": "yasi", "ip": "192.168.1.10", "status": "failed"},
    {"user": "yasi", "ip": "192.168.1.10", "status": "failed"},
]

failed_logins = 0

for event in login_events:
    if event["status"] == "failed":
        failed_logins += 1
        print("Failed login:", event["user"], event["ip"])
    else: 
        print("successful login:", event["user"], event["ip"])    

print("Total failed logins:", failed_logins)