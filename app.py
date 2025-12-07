from flask import Flask, render_template, request
from difflib import SequenceMatcher

app = Flask(__name__)

# Ruta principal para la página
@app.route('/', methods=['GET', 'POST'])
def pagina_principal():
    
    # Aquí voy a guardar los datos para enviarlos al HTML después
    mis_datos = None 
    mensaje_error = None

    # Pata verificar si el usuario apretó el botón y envió un POST
    if request.method == 'POST':
        print("--- EL USUARIO HIZO CLICK EN COMPARAR ---")
        
        # 1. Recibir los archivos
        archivo_evidencia = request.files['archivo_evidencia']
        archivo_sospechoso = request.files['archivo_sospechoso']

        # Verificamos que no estén vacíos los nombres
        if archivo_evidencia.filename == "" or archivo_sospechoso.filename == "":
            mensaje_error = "¡Cuidado! Debes subir ambos archivos para continuar."
            print("Error: El usuario olvidó un archivo.")    
        else:
            # 2. Leer la evidencia
            # Leemos los datos crudos
            lectura1 = archivo_evidencia.read()
            # Lo convertimos a letras
            texto1 = lectura1.decode('utf-8')
            # Quitamos espacios y ponemos mayúsculas
            adn_evidencia = texto1.strip().upper()
            
            print("Evidencia leída: " + adn_evidencia)  # Para verificar si la consola lo leyó bien

            # 3. Leer el sospechoso
            lectura2 = archivo_sospechoso.read()
            texto2 = lectura2.decode('utf-8')
            adn_sospechoso = texto2.strip().upper()
            
            print("Sospechoso leído: " + adn_sospechoso) # Para verificar si la consola lo leyó bien

            # 4. Hacer la comparación
            comparador = SequenceMatcher(None, adn_evidencia, adn_sospechoso)
            
            ratio = comparador.ratio()
            porcentaje = ratio * 100
            porcentaje = round(porcentaje, 2) # Para redondear a 2 decimales
            
            print(f"El porcentaje calculado fue: {porcentaje}%")

            # 5. Veredicto final
            if porcentaje == 100:
                conclusion = "CULPABLE"
            elif porcentaje > 80:
                conclusion = "POSIBLE FAMILIAR"
            else:
                conclusion = "INOCENTE"

            # 6. Guardar en un paquete de datos para la pplantilla de HTML
            mis_datos = {
                "nombre_evidencia": archivo_evidencia.filename,
                "nombre_sospechoso": archivo_sospechoso.filename,
                "match": porcentaje,
                "veredicto": conclusion,
                "longitud_evidencia": len(adn_evidencia),
                "longitud_sospechoso": len(adn_sospechoso)
            }

    # Mostramos la página web
    return render_template('index.html', datos=mis_datos, error=mensaje_error)

# Esto arranca el servidor
if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)