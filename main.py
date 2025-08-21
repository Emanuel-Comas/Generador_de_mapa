# Libreria usada.
import folium

def generar_mapa():
    # Se pide la latitud y longitud al usuario.
    latitud = input("Ingrese la latitud: ")
    longitud = input("Ingrese la longitud: ")

    # Se genera el mapa según la latitud y longitud obtenidad del usuario.
    mapa = folium.Map(
        location = [latitud, longitud],
        # Zoom con el cual se vera el mapa al iniciarse.
        zoom_start = 13
    )
    # Un indicador que aparecera en el mapa, con los siguientes datos.
    folium.Marker(
        # Aqui aparecera el puntero o localizador.
        location = [latitud, longitud],
        # Mensaje que aparecera.
        popup = "Tokyo, Japón",
        # Al apsar el mouse por el puntero/localizador, aparecera este mensaje, si se clickea aparecera el
        # mensaje del 'popup'.
        tooltip = "Click para mas info."
    # Se agrega esta configuración al mapa generado.
    ).add_to(mapa)

    # Finalemnte se guarda en un archivo '.html'.
    mapa.save("mapa.html")
    # Mensaje por consola.
    print("Mapa generado.")

# Ejecución de la función.
generar_mapa()