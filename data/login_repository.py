import requests


class LoginRepository:


    def login(self, usuario):

        url = "http://127.0.0.1:8000/login"


        respuesta = requests.post(
            url,
            json=usuario
        )


        if respuesta.status_code != 200:

            raise Exception(
                respuesta.json()["detail"]
            )


        return respuesta.json()