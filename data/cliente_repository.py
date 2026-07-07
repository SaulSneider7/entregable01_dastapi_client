import requests


class ClienteRepository:


    API="http://127.0.0.1:8000/clientes"



    def listar(self):

        respuesta=requests.get(
            self.API
        )


        if respuesta.status_code != 200:
            raise Exception(
                respuesta.text
            )


        return respuesta.json()



    def obtener(self,id):

        url=f"{self.API}/{id}"


        respuesta=requests.get(url)


        if respuesta.status_code !=200:
            raise Exception(
                respuesta.text
            )


        return respuesta.json()



    def registrar(self,cliente):

        respuesta=requests.post(
            self.API,
            json=cliente
        )


        if respuesta.status_code !=200:
            raise Exception(
                respuesta.text
            )


        return respuesta.json()



    def actualizar(self,id,cliente):

        url=f"{self.API}/{id}"


        respuesta=requests.put(
            url,
            json=cliente
        )


        if respuesta.status_code !=200:
            raise Exception(
                respuesta.text
            )


        return respuesta.json()



    def eliminar(self,id):

        url=f"{self.API}/{id}"


        respuesta=requests.delete(url)


        if respuesta.status_code !=200:
            raise Exception(
                respuesta.text
            )


        return respuesta.json()