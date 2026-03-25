class AuthService:
    USERS = {
        "admin": "password",
        "Mohamed":"kadiatou"
    }

    @staticmethod
    def authenticate(username, password):
       
        
        if username in AuthService.USERS and AuthService.USERS[username] == password:
            return True
        return False