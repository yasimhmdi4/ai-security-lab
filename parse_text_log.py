failed_by_ip = {}

with open("access.log", "r") as file:
    for line in file:
        parts = line.strip().split()
        
        if len(parts) != 4:
            continue
        ip = parts[0]
        user = parts[1]
        status = parts[2]
        path = parts[3]

        print("IP:", ip)
        print("User:", user)
        print("Status:", status)
        print("Path:", path)
        print("---")

        if status == "failed":
            failed_by_ip[ip] = failed_by_ip.get(ip, 0) + 1

print("Failed logins by IP:", failed_by_ip)            