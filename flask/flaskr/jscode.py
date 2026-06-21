

from flask import Blueprint, request, jsonify, render_template

bp = Blueprint('jscode', __name__, url_prefix='/jscode')

@bp.route('/', methods=('GET', 'POST'))
def add():
    if request.method == 'POST':
        a = float(request.form.get('a'))
        b = float(request.form.get('b'))
        operacion = request.form.get('operacion')

        if operacion == 'suma':
            result = a + b
        elif operacion == 'resta':
            result = a - b
        elif operacion == 'multiplicacion':
            result = a * b
        elif operacion == 'division':
            result = a / b if b != 0 else "Error: división por cero"
        else:
            result = "Operación no válida"

        return jsonify(result=result)

    return render_template('fetch.html')
