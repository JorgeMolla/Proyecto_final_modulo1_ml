from modelo import Modelo
from vista import Vista

data = Modelo.leer_archivos()
data_form = Modelo.formatear_datos(data)

def ejecutar_menu():
    while True:
        Vista.menu()
        opcion = input("Elige una opción: ")

        if opcion == "1":
            estaciones = sorted(data_form["ESTACION"].unique())
            Vista.mostrar_estaciones(estaciones)

        elif opcion == "2":
            contaminantes = sorted(data_form["MAGNITUD"].unique())
            Vista.mostrar_contaminantes(contaminantes)

        elif opcion == "3":
            # Mostramos los contaminantes posibles
            contaminantes = sorted(data_form["MAGNITUD"].unique())
            print("\nContaminantes posibles:")
            for c in contaminantes:
                print(c)
            # Recogemos la elección
            eleccion = int(input("\n Elige un contaminante: "))
            # Hacemos el filtro
            df_cont = data_form[data_form["MAGNITUD"] == eleccion]
            ranking = (
                df_cont
                .groupby("ESTACION", as_index=False)["VALOR"]
                .max()
                .sort_values(by="VALOR", ascending=False)
                .head(5)
            )
            Vista.ranking_contaminante(ranking)

        elif opcion == "4":
            # Aquí hay un problema ya que no se cuales son los contaminantes, yo he interpretado que están en la columna
            # magnitud y voy a ir eligiendo uno al azar para responder cada pregunta

            resultados = {}

            # ¿Cuál es la estación con mayor cantidad de emisiones de NO2 en cada año?
            resultados['no2_estacion_por_ano'] = (
                data_form[data_form['MAGNITUD'] == 1]
                .groupby(['ANO', 'ESTACION'])['VALOR']
                .sum()
                .reset_index(name='TOTAL_NO2')
            )

            # ¿Cómo han variado las emisiones de CO en enero a lo largo de los años para todas las estaciones?
            resultados['co_enero'] = (
                data_form[(data_form['MAGNITUD'] == 6) & (data_form['MES'] == 1)]
                .groupby(['ANO', 'ESTACION'])['VALOR']
                .mean()
                .reset_index(name='MEDIA_CO')
            )

            # ¿Qué estación ha superado más veces el límite permitido de PM10 (por ejemplo, 50 μg/m3)?
            resultados['pm10_superaciones'] = (
                data_form[(data_form['MAGNITUD'] == 9) & (data_form['VALOR'] > 50)]
                .groupby('ESTACION')
                .size()
                .reset_index(name='SUPERACIONES')
            )

            # ¿Cuál fue el contaminante más común en cada estación en 2018?
            resultados['contaminante_comun_2018'] = (
                data_form[data_form['ANO'] == 2018]
                .groupby(['ESTACION', 'MAGNITUD'])['VALOR']
                .count()
                .reset_index(name='MEDICIONES')
            )

            # ¿Cómo han cambiado las emisiones promedio de NOx durante 2017 por meses?
            resultados['nox_2017_mensual'] = (
                data_form[(data_form['MAGNITUD'] == 8) & (data_form['ANO'] == 2017)]
                .groupby('MES')['VALOR']
                .mean()
                .reset_index(name='MEDIA_NOX')
            )

            Vista.respuestas_responder(resultados)

        elif opcion == "0":
            print("\n Saliendo")
            break

        else:
            print("\n Opción no válida")