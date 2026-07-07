from flask import Blueprint,render_template,request,redirect,url_for,flash

from business.cliente_service import ClienteService



cliente_bp=Blueprint(
    "cliente",
    __name__
)


service=ClienteService()



@cliente_bp.route("/clientes")
def index():

    clientes=service.listar()


    return render_template(
        "cliente_list.html",
        clientes=clientes
    )




@cliente_bp.route("/clientes/nuevo")
def nuevo():

    return render_template(
        "cliente_new.html"
    )




@cliente_bp.route("/clientes/guardar",
methods=["POST"])
def guardar():

    data=dict(request.form)


    service.guardar(data)


    flash(
        "Cliente registrado"
    )


    return redirect(
        url_for("cliente.index")
    )