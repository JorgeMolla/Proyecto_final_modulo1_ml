import pandas as pd

class Modelo:

    @staticmethod
    def leer_archivos():

        # Leemos todos los archivos
        any_2016 = pd.read_csv("emisiones-2016.csv",sep=";")
        any_2017 = pd.read_csv("emisiones-2017.csv",sep=";")
        any_2018 = pd.read_csv("emisiones-2018.csv",sep=";")
        any_2019 = pd.read_csv("emisiones-2019.csv",sep=";")

        # Unimos todos los archivos en un solo dataframe
        data = pd.concat([any_2016, any_2017, any_2018, any_2019], ignore_index=True)

        # Eliminamos las columnas que no necesitamos
        data = data.drop(columns=["PROVINCIA", "MUNICIPIO"])

        # Eliminamos el resto de columnas que no necesitamos
        data = data.loc[:, ~data.columns.str.startswith("V")]

        return data

    @staticmethod
    def formatear_datos(data):

        # Fijamos las columnas que vamos a dejar
        id_cols = [
            "ESTACION",
            "MAGNITUD",
            "PUNTO_MUESTREO",
            "ANO",
            "MES"
            ]

        # Cogemos los valores diarios
        value_cols = [c for c in data.columns if c.startswith("D")]

        # Usamos melt para pasar de ancho a largo
        df_long = data.melt(
            id_vars=id_cols,
            value_vars=value_cols,
            var_name="DIA",
            value_name="VALOR"
        )

        # Sacamos el número de día
        df_long["DIA"] = df_long["DIA"].str.replace("D", "").astype(int)

        # Creamos la columna de fecha
        df_long["FECHA"] = pd.to_datetime(
            dict(
                year=df_long["ANO"],
                month=df_long["MES"],
                day=df_long["DIA"]),
            errors="coerce"
        )

        # Eliminamos las fechas inválidas
        df_long = df_long.dropna(subset=["FECHA"])

        # Ordenamos por fecha y estación
        df_long = df_long.sort_values(
            by=["ESTACION", "FECHA"]
        ).reset_index(drop=True)

        return df_long