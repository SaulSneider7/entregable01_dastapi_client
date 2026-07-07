from data.login_repository import LoginRepository


class LoginService:


    def __init__(self):

        self.repo = LoginRepository()



    def validar(self, data):

        return self.repo.login(data)