from data.cliente_repository import ClienteRepository



class ClienteService:


    def __init__(self):

        self.repo=ClienteRepository()



    def listar(self):

        return self.repo.listar()



    def obtener(self,id):

        return self.repo.obtener(id)



    def guardar(self,data):

        return self.repo.registrar(data)



    def actualizar(self,id,data):

        return self.repo.actualizar(id,data)



    def eliminar(self,id):

        return self.repo.eliminar(id)