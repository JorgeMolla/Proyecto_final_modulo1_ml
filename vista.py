class Vista:

    @staticmethod
    def mostrar_estaciones(estaciones):
        print("\nEstaciones disponibles:")
        for e in estaciones:
            print(e)

    @staticmethod
    def mostrar_contaminantes(contaminantes):
        print("\nContaminantes:")
        for c in contaminantes:
            print(c)

    @staticmethod
    def ranking_contaminante(ranking):
        print("\nTop 5 estaciones con más emisiones:")
        for _, fila in ranking.iterrows():
            print(f"Estación {fila['ESTACION']} → {fila['VALOR']}")

    @staticmethod
    def respuestas_responder(resultados):
        print("\n========== RESULTADOS ==========\n")

        for nombre, df in resultados.items():

            if nombre == 'no2_estacion_por_ano':
                print("Estación con mayor cantidad de emisiones de NO2 por año\n")
                for ano in df['ANO'].unique():
                    fila = df[df['ANO'] == ano].sort_values('TOTAL_NO2', ascending=False).iloc[0]
                    print(f"   Año {ano}: Estación {fila['ESTACION']} "
                          f"({fila['TOTAL_NO2']:.2f})")

            elif nombre == 'co_enero':
                print("\nEvolución de CO en enero por estaciones\n")
                for _, row in df.iterrows():
                    print(f"   Año {row['ANO']} – Estación {row['ESTACION']}: "
                          f"{row['MEDIA_CO']:.3f}")

            elif nombre == 'pm10_superaciones':
                print("\nSuperaciones del límite de PM10 (50 µg/m³)\n")
                for _, row in df.sort_values('SUPERACIONES', ascending=False).iterrows():
                    print(f"   Estación {row['ESTACION']}: "
                          f"{row['SUPERACIONES']} superaciones")

            elif nombre == 'contaminante_comun_2018':
                print("\nContaminante más común por estación en 2018\n")
                for est in df['ESTACION'].unique():
                    fila = df[df['ESTACION'] == est].sort_values('MEDICIONES', ascending=False).iloc[0]
                    print(f"   Estación {est}: Magnitud {fila['MAGNITUD']} "
                          f"({fila['MEDICIONES']} mediciones)")

            elif nombre == 'nox_2017_mensual':
                print("\nEvolución mensual de NOx en 2017\n")
                for _, row in df.iterrows():
                    print(f"   Mes {int(row['MES']):02d}: "
                          f"{row['MEDIA_NOX']:.2f}")

    @staticmethod
    def menu():

        menu = {
            "1": "Mostrar estaciones",
            "2": "Mostrar contaminantes",
            "3": "Ranking por contaminante",
            "4": "Respuestas a responder",
            "0": "Salir"
        }

        print("\n----- MENU -----")
        for opcion in sorted(menu.keys()):
            print(f"{opcion}. {menu[opcion]}")