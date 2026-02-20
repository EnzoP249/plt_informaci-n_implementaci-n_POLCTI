# -*- coding: utf-8 -*-
"""
Created on Fri Feb 13 16:33:04 2026

@author: Enzo
"""

###############################################################################
# PROYECTO PARA LA ESTRUCTURACIÓN DE LA INFORMACIÓN EN TORNO A LA POLCTI#######
###############################################################################

# Se implementan las principales librerias que serán utilizadas
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# Se utiliza la fuente de información primaria con respecto a la Política Nacional de Ciencia, Tecnología e Innovación

op = pd.read_excel("insumos_RDBMS_POLCTI_SINACTI.xlsx", sheet_name="OP", header=0)
op.shape
op.columns


# Información de los indicadores de los Objetivos Prioritarios
indicador_obj = pd.read_excel("insumos_RDBMS_POLCTI_SINACTI.xlsx", sheet_name="INDICADORES_OBJ", header=0)
indicador_obj.shape
indicador_obj.columns


# Información de los lineamientos
lineamiento = pd.read_excel("insumos_RDBMS_POLCTI_SINACTI.xlsx", sheet_name="LINEAMIENTO", header=0)
lineamiento.shape
lineamiento.columns

# Información de los servicios
servicio = pd.read_excel("insumos_RDBMS_POLCTI_SINACTI.xlsx", sheet_name="SERVICIO", header=0)
servicio.shape
servicio.columns

servicio_proveedor = pd.read_excel("insumos_RDBMS_POLCTI_SINACTI.xlsx", sheet_name="SERVICIO_PROVEEDOR", header=0)
servicio_proveedor
servicio_proveedor.shape
servicio_proveedor.columns 

# Información de los proveedores
proveedor = pd.read_excel("insumos_RDBMS_POLCTI_SINACTI.xlsx", sheet_name="PROVEEDOR", header=0)
proveedor.shape
proveedor.columns

# Información de los actores
actor = pd.read_excel("insumos_RDBMS_POLCTI_SINACTI.xlsx", sheet_name="ACTOR", header=0)
actor.shape
actor.columns

# Información de los sectores
sector = pd.read_excel("insumos_RDBMS_POLCTI_SINACTI.xlsx", sheet_name="SECTOR", header=0)
sector.shape
sector.columns


# Información de los indicadores de servicios
indicador_serv = pd.read_excel("insumos_RDBMS_POLCTI_SINACTI.xlsx", sheet_name="INDICADORES_SERV", header=0)
indicador_serv.shape
indicador_serv.columns

# Información de las actividades operativas
actividad_operativa = pd.read_excel("insumos_RDBMS_POLCTI_SINACTI.xlsx", sheet_name="ACTIVIDAD_OPERATIVA", header=0)
actividad_operativa.shape
actividad_operativa.columns


###############################################################################
# ESQUEMA LÓGICO DEL DBMS RELACIONAL DE LA POLCTI
###############################################################################

# En primer lugar, se relaciona el dataframe sector con el dataframe actor
fusion1 = pd.merge(actor, sector, on="COD_SECTOR", how="left")

# En segundo lugar, se relaciona el dataframe proveedor con el dataframe fusion1
fusion2 = pd.merge(proveedor, fusion1, on="COD_ACTOR", how="left")


# En tercer lugar, se relaciona el dataframe servicio_proveedor con fusion2
fusion3 = pd.merge(servicio_proveedor, fusion2, on="COD_PROVEEDOR", how="left")

# En cuarto lugar, se relaciona el dataframe servicio con fusion3
fusion4 = pd.merge(fusion3, servicio, on="COD_SERVICIO", how="left")


# En quinto lugar, se relaciona el dataframe fusion4 con lineamiento
fusion5 = pd.merge(fusion4, lineamiento, on="COD_LINEAMIENTO", how="left")

# En sexto lugar, se relaciona el dataframe fusion5 con OP
fusion6 = pd.merge(fusion5, op, on="COD_OP", how="left")


# En septimo lugar, se relaciona el dataframe fusion6 con indicador_serv
fusion7 = pd.merge(indicador_serv,fusion6, on="COD_SERVICIO", how="left")


# Se organiza el dataframe y se envia a un archivo xlsx
fusion7.columns
fusion7 = fusion7[["COD_OP","NOMBRE_OP", "COD_LINEAMIENTO", "NOMBRE_LINEAMIENTO", "COD_SERVICIO", "NOMBRE_SERVICIO", "TIPO_SERVICIO", "ALCANCE_SERVICIO",
                   "COD_PROVEEDOR", "NOMBRE_PROVEEDOR", "COD_ACTOR", "NOMBRE_ACTOR", "COD_SECTOR", "NOMBRE_SECTOR",
                   "COD_INDICADOR_SRV", "NOMBRE_INDICADOR_SRV", "TIPO_INDICADOR","RESPONSABLE_INDICADOR", 'Año_2024', 'Año_2025', 'Año_2026', 'Año_2027', 'Año_2028', 'Año_2029',
                   'Año_2030']]


# En octavo lugar, se relaciona el dataframe op con el dataframe actividad operativa
fusion8 = pd.merge(fusion7, actividad_operativa, on="COD_SERVICIO", how="left")


######################################################################################################
# ANALISIS DEL ESTADO DE LAS ASISTENCIAS TÉCNCIAS PARA LA IMPLEMENTACIÓN DE LOS SERVICIOS DE LA POLCTI
######################################################################################################

# Considerando el dataframe fusion7, se construye un subdataframe
asistencia = fusion7[["COD_OP", "NOMBRE_OP", "COD_LINEAMIENTO", 'NOMBRE_LINEAMIENTO',
                      'COD_SERVICIO', 'NOMBRE_SERVICIO', 'TIPO_SERVICIO', 'ALCANCE_SERVICIO',
                      "COD_ACTOR", "NOMBRE_ACTOR"]]

asistencia = asistencia.drop_duplicates(subset=["COD_SERVICIO"])
asistencia.shape
asistencia.columns

# Se crean tres columnas al dataframe asistencia
asistencia["ESTADO_SERVICIO"] = ""
asistencia["ESTADO_IND_COBERTURA"] = ""
asistencia["ESTADO_IND_CALIDAD"] = ""
asistencia["ESTADO_ACT_OPERATIVA"] = ""


# Se llenan algunas filas de las columnas creadas para potenciales análisis
cols = [
    "ESTADO_SERVICIO",
    "ESTADO_IND_CALIDAD",
    "ESTADO_IND_COBERTURA",
    "ESTADO_ACT_OPERATIVA"
]

asistencia.loc[
    asistencia["COD_ACTOR"] == "R.19",
    cols
] = "Sin cambios"


asistencia.loc[
    asistencia["COD_ACTOR"] == "R.17",
    cols
] = "Sin cambios"


asistencia.loc[
    asistencia["COD_ACTOR"] == "R.02",
    cols
] = "Sin cambios"


# Se procede a rellenar la información del SENAMHI
asistencia.loc[80,"ESTADO_SERVICIO"] = "Sin cambios"
asistencia.loc[80, "ESTADO_IND_COBERTURA"] = "Modificación en línea base"
asistencia.loc[80, "ESTADO_IND_CALIDAD"] = "Sin cambios"
asistencia.loc[80, "ESTADO_ACT_OPERATIVA"] = "Sin cambios"


# Se procede a rellenar la información del ITP
asistencia.loc[92,"ESTADO_SERVICIO"] = "Sin cambios"
asistencia.loc[92, "ESTADO_IND_CALIDAD"] = "Sin cambios"
asistencia.loc[92, "ESTADO_IND_COBERTURA"] = "Sin cambios"
asistencia.loc[92, "ESTADO_ACT_OPERATIVA"] = "Sin cambios"


# Se procede a rellenar la información del IPEN
asistencia.loc[
    asistencia["COD_ACTOR"] == "R.11",
    cols
] = "No reporta"


# Se procede a rellenar la información del INS
asistencia.loc[
    asistencia["COD_SERVICIO"] == "S.04.04.11",
    cols
] = [
    "Sin cambios",
    "Modificación en línea base",
    "Modificación en línea base",
    "Sin cambios"
]
     

# Se procede a rellenar la información del INIA
asistencia.loc[
    asistencia["COD_SERVICIO"] == "S.04.04.10",
    cols
] = [
    "Modificación",
    "Modificación de ficha",
    "Modificación de ficna",
    "Modificación de ficha"
]


asistencia.loc[
    asistencia["COD_SERVICIO"] == "S.04.04.07",
    cols
] = [
    "Modificación",
    "Modificación de ficha",
    "Modificación de ficna",
    "Modificación de ficha"
]

   
asistencia.loc[
    asistencia["COD_SERVICIO"] == "S.04.04.08",
    cols
] = [
    "Sin cambios",
    "Sin cambios",
    "Sin cambios",
    "Sin cambios"
]  


# Se procede a rellenar la información del INGEMMET
asistencia.loc[
    asistencia["COD_ACTOR"] == "R.12",
    cols
] = "No reporta"


# Se procede a rellenar la información del INAIGEM
asistencia.loc[
    asistencia["COD_SERVICIO"] == "S.04.04.06",
    cols
] = [
    "Sin cambios",
    "Sin cambios",
    "Sin cambios",
    "Actualizado"
]

     
# Se procede a rellenar la información del IMARPE
asistencia.loc[
    asistencia["COD_SERVICIO"] == "S.04.04.05",
    cols
] = [
    "Sin cambios",
    "Sin cambios",
    "Sin cambios",
    "Sin cambios"
]


# Se procede a rellenar la información del IIAP
asistencia.loc[
    asistencia["COD_SERVICIO"] == "S.04.04.04",
    cols
] = [
    "Sin cambios",
    "Sin cambios",
    "Modificación de línea base",
    "Actualizado"
]
     
     
asistencia.loc[
    asistencia["COD_SERVICIO"] == "S.02.02.02",
    cols
] = [
    "Sin cambios",
    "Sin cambios",
    "Sin cambios",
    "Actualizado"
]
   
     
# Se procede a rellenar la información del IGP
asistencia.loc[
    asistencia["COD_SERVICIO"] == "S.04.03.03",
    cols
] = [
    "Modificación",
    "Modificación de ficha",
    "Modificación de ficha",
    "Actualizado"
]     
     
     
asistencia.loc[
    asistencia["COD_SERVICIO"] == "S.04.04.03",
    cols
] = [
    "No hay información",
    "No hay información",
    "No hay información",
    "No hay información"
]     
     

# Se procede a rellenar la información del CONCYTEC
asistencia.loc[
    asistencia["COD_ACTOR"] == "R.01",
    cols
] = "Sin cambios"
     

# Se procede a rellenar la información de los gobiernos regionales
asistencia.loc[
    asistencia["COD_ACTOR"] == "R.04",
    cols
] = "No reporta"


# al 18 de febrero de 2026, se reemplaza los valores vacios con la etiqueta sin información
asistencia["ESTADO_SERVICIO"] = asistencia["ESTADO_SERVICIO"].replace(r'^\s*$', 'Sin información', regex=True)
asistencia["ESTADO_IND_CALIDAD"] = asistencia["ESTADO_IND_CALIDAD"].replace(r'^\s*$', 'Sin información', regex=True)
asistencia["ESTADO_IND_COBERTURA"] = asistencia["ESTADO_IND_COBERTURA"].replace(r'^\s*$', 'Sin información', regex=True)
asistencia["ESTADO_ACT_OPERATIVA"] = asistencia["ESTADO_ACT_OPERATIVA"].replace(r'^\s*$', 'Sin información', regex=True)


# Se analiza preliminarmente una distribución del estado de los servicios en torno a si variaron o no 
asistencia.ESTADO_SERVICIO.value_counts()
asistencia.ESTADO_SERVICIO.value_counts(normalize=True).round(3)*100

# Se analiza la distribución del estado del indicador de calidad
asistencia.ESTADO_IND_CALIDAD.value_counts(normalize=True).round(3)*100

# Se analiza la distribución del estado del indicador de cobertura
asistencia.ESTADO_IND_COBERTURA.value_counts(normalize=True).round(3)*100

# Se analiza la distribución del estado de las actividades operativas
asistencia.ESTADO_ACT_OPERATIVA.value_counts(normalize=True).round(3)*100

###############################################################################
# ANÁLISIS DE LA VERIFICACIÓN DE LOS SERVICIOS EN LOS PLANES ESTRATÉGICOS
###############################################################################

# Se considera el dataframe fusion8
fusion8.columns

matriz = fusion8[["COD_OP", "NOMBRE_OP", "COD_LINEAMIENTO", "NOMBRE_LINEAMIENTO",
                  "COD_SERVICIO", "NOMBRE_SERVICIO", "TIPO_SERVICIO", "ALCANCE_SERVICIO",
                  "NOMBRE_ACTOR", "NOMBRE_AO", "NOMBRE_INDICADOR_SRV", "TIPO_INDICADOR"]]


# Se crean dos columnas adicionales al dataframe matriz
matriz["ACTIVIDAD_POI"] = ""
matriz["INDICADOR_AEI"] = ""
matriz["VERIFICACION_SERV"] = ""


# Se reorganiza el dataframe matriz
matriz.columns
matriz = matriz[["COD_OP", "NOMBRE_OP", "COD_LINEAMIENTO", "NOMBRE_LINEAMIENTO",
                  "COD_SERVICIO", "NOMBRE_SERVICIO", "TIPO_SERVICIO", "ALCANCE_SERVICIO",
                  "NOMBRE_ACTOR", "NOMBRE_AO", "ACTIVIDAD_POI","VERIFICACION_SERV","NOMBRE_INDICADOR_SRV", "TIPO_INDICADOR", "INDICADOR_AEI"]]


matriz.loc[matriz["COD_SERVICIO"] == "S.01.02.01", "ACTIVIDAD_POI"] = "RO.CO.DP.01. Promoción y fortalecimiento del SINACTI"
matriz.loc[matriz["COD_SERVICIO"] == "S.01.02.02", "ACTIVIDAD_POI"] = "RO.CO.IT.12. Capacitación de gestores tecnológicos en metodologías de innovación y transferencia tecnológica/RO.CO.IT.14.Asistencia técnica a emprendimientos universitarios con potencial de transferencia tecnológica/RO.CO.IT.15.Asistencia técnica y acompañamiento a Oficinas de Transferencia Tecnológica (OTT) en universidades e IPIs"
matriz.loc[matriz["COD_SERVICIO"] == "S.01.04.01", "ACTIVIDAD_POI"] = "RO.CO.CT.02. Elaboración, actualización y/o implementación  de instrumentos y/o documentos técnicos vinculados al desarrollo y/o promoción de la Ciencia, Tecnología y Talentos"
matriz.loc[matriz["COD_SERVICIO"] == "S.01.04.02", "ACTIVIDAD_POI"] = "RO.CO.CT.23. Implementación de espacios de vinculación académica y científica entre instituciones de educación superior y de educación básica orientadas al fomento de la vocación científica en los estudiantes"




