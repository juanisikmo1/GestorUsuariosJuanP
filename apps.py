from flask import Flask, render_template, request, redirect, flash, session, url_for
from database import conectar

apps = Flask(__name__)
apps.secret_key = "clave_secreta"


#  MOSTRAR LOGIN
@apps.route('/')
def mostrar_login():
    return render_template("login.html")


#  INDEX (PROTEGIDO)
@apps.route('/index')
def index():
    if 'usuario' not in session:
        return redirect(url_for('mostrar_login'))
    
    con = conectar()
    cursor = con.cursor()

    sql = "SELECT * FROM usuarios"
    cursor.execute(sql)
    lista = cursor.fetchall()

    sql = "SELECT * FROM empleados"
    cursor.execute(sql)
    empleados = cursor.fetchall()

    return render_template("index.html", usuario=session['usuario'], lista=lista, empleados=empleados)

# PROCESAR LOGIN
@apps.route('/login', methods=["POST"])
def login_form():

    user = request.form['txtusuario']
    password = request.form['txtcontrasena']

    con = conectar()
    cursor = con.cursor()

    sql = "SELECT * FROM usuarios WHERE usuario = %s AND password = %s"
    cursor.execute(sql, (user, password))

    resultado = cursor.fetchone()

    if resultado:
        rol = resultado[3]

        #  GUARDAR SESIÓN
        session['usuario'] = user
        session['rol'] = rol

        if rol == "admin":
            return redirect(url_for('index'))
        else:
            return "Bienvenido empleado"
    else:
        flash("Usuario o contraseña incorrecta", "danger")
        return redirect(url_for('mostrar_login'))

#  LOGOUT
@apps.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('mostrar_login'))


#  GUARDAR USUARIO
@apps.route('/guardar_usuario', methods=['POST'])
def guardar_usuario():
    if 'usuario' not in session:
        return redirect(url_for('mostrar_login'))

    usuario = request.form['txtusuario']
    password = request.form['txtcontrasena']
    rolusu = request.form['txtrol']
    documento = request.form['txtdocumento']

    con = conectar()
    cursor = con.cursor()

    cursor.execute("SELECT * FROM usuarios WHERE documento = %s", (documento,))
    existente = cursor.fetchone()

    if existente:
        flash("Usuario con este documento ya existe", "warning")
    else:
        sql = "INSERT INTO usuarios (usuario, password, rol, documento) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (usuario, password, rolusu, documento))
        con.commit()
        flash("Usuario registrado correctamente", "success")

    return redirect(url_for('index'))

#crear una ruta para eliminar usuario tipo empleado
@apps.route('/eliminar/<int:id>')
def eliminarusu(id):
    if 'usuario' not in session:
        return redirect(url_for('login'))

    con = conectar()
    cursor = con.cursor()

    #buscar el usuario
    sql = "SELECT rol FROM usuarios WHERE id_usu = %s"
    cursor.execute(sql, (id,))
    usuario = cursor.fetchone()

    #validar el rol de usuario
    if usuario:
        rol = usuario[0]
        if rol == 'admin':
            flash("No se puede eliminar el administrador", "danger")
        else:
            cursor.execute("DELETE FROM usuarios WHERE id_usu = %s", (id,))
            con.commit()
            flash("Usuario eliminado correctamente", "success")

    cursor.close()
    con.close()
    return redirect(url_for('index'))

#  GUARDAR EMPLEADO
@apps.route('/guardar_empleado', methods=['POST'])
def guardar_empleado():

    nombre = request.form['txtnombre']
    apellido = request.form['txtapellido']
    documento = request.form['txtdocumento']
    cargo = request.form['txcargo']
    horasextras = int(request.form['txthorasextras'])
    bonificacion = float(request.form['txtbonificacion'])
    id_dep = request.form['txtarea']

    #salario base
    if cargo.lower() == "gerente":
        salariobase = 5000000
    elif cargo.lower() == "administrador":
        salariobase = 3500000
    elif cargo.lower() == "contador":
        salariobase = 2800000
    else:
        salariobase = 1800000

    totalextras = horasextras * 3000
    salariobru = salariobase + totalextras + bonificacion
    salud = salariobru * 0.04
    pension = salariobru * 0.04
    salarioneto = salariobru - salud - pension


    con = conectar()
    cursor = con.cursor()

    cursor.execute("SELECT * FROM empleados WHERE documento = %s", (documento,))
    existente = cursor.fetchone()

    if existente:
        flash("Empleado con este documento ya existe", "warning")
    else:
        cursor.execute("""INSERT INTO empleados (documento, nombre, apellido, cargo, salariobase, horasextras, bonificacion, salud, pension, salarioneto, id_dep)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (documento, nombre, apellido, cargo, salariobase, horasextras, bonificacion, int(salud), int(pension), int(salarioneto), id_dep))

        con.commit()
        flash("Empleado registrado correctamente", "success")

    return redirect(url_for('index'))

#eliminar empleado

@apps.route('/eliminaremple/<int:id>')
def eliminaremple(id):
    con = conectar()
    cursor = con.cursor()
    
    
    cursor.execute("DELETE FROM empleados WHERE id = %s", (id,))
    con.commit()
    flash("Empleado eliminado correctamente", "success")
    cursor.close()
    con.close()
    return redirect(url_for("index"))

if __name__ == '__main__':
    apps.run(debug=True)