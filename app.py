#!/usr/bin/env python3
import sys

# Stored credentials (INTENTIONALLY WEAK)
REAL_USER = "admin"
REAL_PASS = "bikal"   # <-- plain text

def authenticate(user, password):
    if user == REAL_USER and password == REAL_PASS:
        return True
    return False

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: auth.py <username> <password>")
        sys.exit(1)

    user = sys.argv[1]
    passwd = sys.argv[2]

    if authenticate(user, passwd):
        print("SUCCESS")
    else:
        print("FAIL")
