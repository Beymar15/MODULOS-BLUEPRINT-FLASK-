from flask import blueprints, render_template, redirect, url_for

calculadora_bp = blueprints("calculadora",__name__,template_folder="templates")

@calculadora_bp .route("/")
def index():
    return render_template("index.html")


@calculadora_bp.route("/suma/<int:num1><int:num2>")
def suma(num1, num2):
    return str(num1 + num2)

@calculadora_bp.route("restar/<int:num1>/<int:num2>")
def resta(num1, num2):
    return str(num1 - num2)




