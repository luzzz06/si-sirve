from flask import Flask, render_template, request, redirect, url_for, flash, session

app = Flask(__name__)
app.config["SECRET_KEY"] = "una_clave_secreta_muy_larga_y_dificil_de_adivinar"

# Página principal
@app.route('/')
def Tindex():
    return render_template("index.html")

# Secciones
@app.route('/registro')
def registro():
    return render_template("registro.html")

@app.route('/animales')
def animales():
    return render_template("animales.html")

@app.route('/vehiculos')
def vehiculos():
    return render_template("vehiculos.html")

@app.route('/maravillas')
def maravillas():
    return render_template("maravillas.html")

@app.route('/acerca_de_mi')
def acerca():
    return render_template("acerca_de_mi.html")

# Registro de usuario
@app.route('/registrame', methods=["GET", "POST"])
def registrame():
    if request.method == "POST":
        nombreCompleto = request.form["nombreCompleto"]
        email = request.form["email"]
        password = request.form["password"]
        confirmPassword = request.form["confirmPassword"]
        fechaNacimiento = request.form["fechaNacimiento"]
        genero = request.form["genero"]
        biografia = request.form["biografia"]
        checkNotificaciones = request.form.get("checkNotificaciones")
        checkTerminos = request.form.get("checkTerminos")

        if password != confirmPassword:
            flash("Las contraseñas no coinciden. Intenta nuevamente.", "danger")
            return render_template("registro.html")

        flash(f"¡Registro exitoso para el usuario: {nombreCompleto}!", "success")
        return redirect(url_for("Tindex"))

    return render_template("registro.html")

# Login
@app.route('/login', methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = request.form["usuario"]
        password = request.form["password"]

        # Validación básica (puedes conectar con base de datos aquí)
        if usuario == "admin" and password == "1234":
            session["usuario_nombre"] = usuario
            flash("Inicio de sesión exitoso", "success")
            return redirect(url_for("Tindex"))
        else:
            flash("Usuario o contraseña incorrectos", "danger")
            return render_template("login.html")

    return render_template("login.html")

# Logout
@app.route('/logout')
def logout():
    session.pop("usuario_nombre", None)
    flash("Sesión cerrada correctamente", "info")
    return redirect(url_for("Tindex"))

if __name__ == "__main__":
    app.run(debug=True)