# AI Security Lab

A Python-based login security analyzer for detecting suspicious authentication activity in JSON log data.

## What it detects

- Repeated failed login attempts by user
- Repeated failed login attempts by IP address
- Suspicious user and IP combinations
- One IP address targeting multiple users
- A successful login after repeated failed attempts from the same user and IP

## Dataset

The included sample dataset contains 500 synthetic login events with:

- Username
- IP address
- Login status
- Timestamp
- Device

The dataset includes normal activity and simulated attack patterns. It does not contain real user data.

## How to run

```bash
python analyze_login_json.py
```

## Example finding

```text
CRITICAL ALERT: Successful login after 35 failed attempts: yasi 203.0.113.77
```

This finding indicates a possible account compromise because the successful login came from the same IP address that produced 35 failed attempts.

## Skills practiced

- Python
- JSON log analysis
- Dictionaries and sets
- Error handling
- Authentication attack detection
- Git and GitHub

## Project status

This is a learning project and the first step in a broader AI security and red teaming portfolio.
