from flask import Blueprint, render_template, request, redirect, url_for, flash, session

from business.pedido_service import PedidoService
from business.cliente_service import ClienteService



pedido_bp = Blueprint(
    "pedido",
    __name__
)



service = PedidoService()

cliente_service = ClienteService()



# =====================================
# LISTAR PEDIDOS
# =====================================

@pedido_bp.route("/pedidos")
def index():


    if "usuario" not in session:
        return redirect(
            url_for("login.login")
        )


    pedidos = service.listar()


    return render_template(
        "pedido_list.html",
        pedidos=pedidos
    )





# =====================================
# FORMULARIO NUEVO PEDIDO
# =====================================

@pedido_bp.route("/pedidos/nuevo")
def nuevo():


    if "usuario" not in session:
        return redirect(
            url_for("login.login")
        )


    clientes = cliente_service.listar()



    return render_template(
        "pedido_new.html",
        clientes=clientes
    )





# =====================================
# GUARDAR PEDIDO
# =====================================

@pedido_bp.route(
    "/pedidos/guardar",
    methods=["POST"]
)
def guardar():


    try:


        data = dict(request.form)



        data["id_cliente"] = int(
            data["id_cliente"]
        )



        data["cantidad"] = int(
            data["cantidad"]
        )



        data["precio"] = float(
            data["precio"]
        )



        data["total"] = (

            data["cantidad"] *

            data["precio"]

        )



        service.guardar(
            data
        )



        flash(
            "Pedido registrado correctamente"
        )



    except Exception as e:


        flash(
            str(e)
        )



    return redirect(
        url_for("pedido.index")
    )







# =====================================
# EDITAR PEDIDO
# =====================================

@pedido_bp.route(
    "/pedidos/editar/<int:id>"
)
def editar(id):


    if "usuario" not in session:
        return redirect(
            url_for("login.login")
        )



    pedido = service.obtener(id)



    clientes = cliente_service.listar()



    return render_template(
        "pedido_edit.html",
        pedido=pedido,
        clientes=clientes
    )








# =====================================
# ACTUALIZAR PEDIDO
# =====================================

@pedido_bp.route(
    "/pedidos/actualizar/<int:id>",
    methods=["POST"]
)
def actualizar(id):

    try:

        data = dict(request.form)


        data["id_cliente"] = int(
            data["id_cliente"]
        )


        data["cantidad"] = int(
            data["cantidad"]
        )


        data["precio"] = float(
            data["precio"]
        )


        data["total"] = (
            data["cantidad"] *
            data["precio"]
        )


        service.actualizar(
            id,
            data
        )


        flash(
            "Pedido actualizado correctamente"
        )


    except Exception as e:

        flash(str(e))


    return redirect(
        url_for("pedido.index")
    )




# =====================================
# ELIMINAR PEDIDO
# =====================================

@pedido_bp.route(
    "/pedidos/eliminar/<int:id>"
)
def eliminar(id):


    try:


        service.eliminar(id)



        flash(
            "Pedido eliminado correctamente"
        )



    except Exception as e:


        flash(
            str(e)
        )



    return redirect(
        url_for("pedido.index")
    )