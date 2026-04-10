from flask import Flask, render_template, request,redirect
from database import conectar
#crear la app del proyecto

app = Flask(__name__)

#crear la ruta principal

@app.route('/')
def inicio():
    return render_template('index.html')
#crear la ruta para registrar usuarios

@app.route('/guardar_usuario', methods=['POST'])
def guardar_usuario():

    usuario = request.form['txtusuario']
    password = request.form['txtcontrasena']
    rolusu = request.form['txtrol']
    documento = request.form['txtdocumento']

     #llamar a  la conexion
    con = conectar()
    cursor = con.cursor()

    #crear la consulta SQL para insertar el usuario
    sql = "INSERT INTO usuarios (usuario, password, rol, documento) VALUES (%s, %s, %s, %s)"
    values = (usuario, password, rolusu, documento)

    #ejecutar la consulta
    cursor.execute(sql, values)
    con.commit()

    return redirect('/')

#  GUARDAR EMPLEADO
@app.route('/guardar_empleado', methods=['POST'])
def guardar_empleado():

    nombre = request.form['txtnombre']
    apellido = request.form['txtapellido']
    documento = request.form['txtdocumento']
    cargo = request.form['txcargo']
    horasextras = request.form['txthorasextras']
    bonificacion = request.form['txtbonificacion']
    area = request.form['txtarea']

    con = conectar()
    cursor = con.cursor()

    sql = "INSERT INTO empleados (nombre, apellido, documento, cargo, horas_extras, bonificacion, area) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    values = (nombre, apellido, documento, cargo, horasextras, bonificacion, area)
    
    cursor.execute(sql, values)
    con.commit()

if __name__ == '__main__':
    app.run(debug=True)