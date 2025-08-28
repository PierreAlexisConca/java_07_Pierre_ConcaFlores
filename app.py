from flask import Flask, render_template, request, jsonify

#inicializar mi framework flask
app = Flask(__name__)

#rutas
@app.route('/')
def index():
    return render_template('index.html')

#ejecutar el servidor
if __name__ == '__main__':
    app.run(debug=True)
    