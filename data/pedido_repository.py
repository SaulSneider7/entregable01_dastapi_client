import requests


class PedidoRepository:


    def listar(self):

        url="http://127.0.0.1:8000/pedidos"

        respuesta=requests.get(url)


        if respuesta.status_code != 200:
            raise Exception(respuesta.text)


        return respuesta.json()



    def guardar(self,pedido):


        url="http://127.0.0.1:8000/pedidos"



        respuesta=requests.post(
            url,
            json=pedido
        )


        if respuesta.status_code != 200:

            raise Exception(
                respuesta.text
            )


        return respuesta.json()





    def obtener(self,id):


        url=f"http://127.0.0.1:8000/pedidos/{id}"



        respuesta=requests.get(url)



        if respuesta.status_code != 200:

            raise Exception(
                respuesta.text
            )


        return respuesta.json()





    def actualizar(self,id,pedido):


        url=f"http://127.0.0.1:8000/pedidos/{id}"



        respuesta=requests.put(
            url,
            json=pedido
        )



        if respuesta.status_code != 200:

            raise Exception(
                respuesta.text
            )


        return respuesta.json()






    def eliminar(self,id):


        url=f"http://127.0.0.1:8000/pedidos/{id}"



        respuesta=requests.delete(url)



        if respuesta.status_code != 200:

            raise Exception(
                respuesta.text
            )


        return respuesta.json()