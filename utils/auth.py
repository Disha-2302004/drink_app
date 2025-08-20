import json

def check_credentials(username, password, users_file):
    try:
        with open(users_file, "r") as f:
            users = json.load(f)
        return users.get(username) == password
    except FileNotFoundError:
        return False
