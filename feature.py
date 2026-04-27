# login to the webpage using username and password

class AuthSession:
    def __init__(self):
        self.active_sessions = set()  # Track usernames with active sessions

    def login(self, user_name, password):
        correct_username = "admin"
        correct_password = "password123"
        if user_name == correct_username and password == correct_password:
            self.active_sessions.add(user_name)
            print(f"User '{user_name}' logged in.")
            return True
        else:
            print("Invalid credentials.")
            return False

    def logout(self, user_name):
        if user_name in self.active_sessions:
            self.active_sessions.remove(user_name)
            print(f"User '{user_name}' logged out.")
            return True
        else:
            print(f"User '{user_name}' is not logged in.")
            return False

    def is_logged_in(self, user_name):
        return user_name in self.active_sessions



