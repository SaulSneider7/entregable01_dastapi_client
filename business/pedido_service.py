from data.pedido_repository import PedidoRepository



class PedidoService:


    def __init__(self):

        self.repo = PedidoRepository()



    def listar(self):

        return self.repo.listar()



    def guardar(self,data):

        return self.repo.guardar(data)



    def obtener(self,id):

        return self.repo.obtener(id)



    def actualizar(self,id,data):

        return self.repo.actualizar(id,data)



    def eliminar(self,id):

        return self.repo.eliminar(id)