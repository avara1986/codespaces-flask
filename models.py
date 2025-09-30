from hashlib import md5


LIST_OF_USERS = {}

class User:
    def __init__(self, username, password):
        self.username = username
        self.password = md5(password.encode("utf-8"))
    
    def check_password(self, password):
        return self.password == md5(password.encode("utf-8"))
    

def register_user(username, password):
    user = User(username, password)
    if username in LIST_OF_USERS:
        raise ValueError("User already exists")
    LIST_OF_USERS.update({username: user})
    return user

def login(username, password):
    if key not in LIST_OF_USERS:
        raise ValueError("User doesn't exist")
    user = LIST_OF_USERS[username]
    if not user.check_password(password):
        raise ValueError("Invalid password")
    return user
    