from flask import Flask, render_template, request

app = Flask(__name__)


# Ruta para el Menú Principal
@app.route('/')
def index():
    return render_template('index.html')


# Ruta para el Ejercicio 1: Cálculo de Compras
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        # Recogemos los datos del formulario
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])

        precio_tarro = 9000
        total_sin_descuento = cantidad * precio_tarro
        descuento = 0

        # Lógica de descuentos solicitada [cite: 33, 34]
        if 18 <= edad <= 30:
            descuento = total_sin_descuento * 0.15  # 15% descuento
        elif edad > 30:
            descuento = total_sin_descuento * 0.25  # 25% descuento
        # Menores de 18 no tienen descuento

        total_pagar = total_sin_descuento - descuento

        return render_template('ejercicio1.html',
                               nombre=nombre,
                               total_sin_descuento=total_sin_descuento,
                               descuento=descuento,
                               total_pagar=total_pagar)
    return render_template('ejercicio1.html')


# Ruta para el Ejercicio 2: Inicio de Sesión
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = None
    if request.method == 'POST':
        usuario = request.form['usuario']
        contrasena = request.form['contrasena']

        # Verificación de usuarios "juan" y "pepe" [cite: 38, 39]
        if usuario == 'juan' and contrasena == 'admin':
            mensaje = f"Bienvenido administrador {usuario}"
        elif usuario == 'pepe' and contrasena == 'user':
            mensaje = f"Bienvenido usuario {usuario}"
        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template('ejercicio2.html', mensaje=mensaje)


if __name__ == '__main__':
    app.run(debug=True)