from flask import Blueprint, render_template, request, redirect, url_for, session, flash

from business.login_service import LoginService


login_bp = Blueprint(
    "login",
    __name__
)


service = LoginService()



@login_bp.route("/")
def inicio():

    return redirect(
        url_for("login.login")
    )



@login_bp.route("/login")
def login():

    return render_template(
        "login.html"
    )



@login_bp.route("/validar", methods=["POST"])
def validar():

    try:

        data = dict(request.form)


        resultado = service.validar(data)


        session["usuario"] = resultado["usuario"]


        return redirect(
            url_for("pedido.index")
        )


    except Exception as e:

        flash(
            str(e)
        )


        return redirect(
            url_for("login.login")
        )



@login_bp.route("/logout")
def logout():

    session.clear()


    return redirect(
        url_for("login.login")
    )