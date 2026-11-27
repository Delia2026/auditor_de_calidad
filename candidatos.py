candidatos = [
{"id": "C01", "grupo": "Grupo_1", "experiencia_anos": 5, "puntaje_tecnico": 88, 
"contratado": True},
{"id": "C02", "grupo": "Grupo_1", "experiencia_anos": 4, "puntaje_tecnico": 82, 
"contratado": True},
{"id": "C03", "grupo": "Grupo_1", "experiencia_anos": 6, "puntaje_tecnico": 91, 
"contratado": True},
{"id": "C04", "grupo": "Grupo_1", "experiencia_anos": 2, "puntaje_tecnico": 65, 
"contratado": False},
{"id": "C05", "grupo": "Grupo_1", "experiencia_anos": 3, "puntaje_tecnico": 79, 
"contratado": True},
{"id": "C06", "grupo": "Grupo_2", "experiencia_anos": 5, "puntaje_tecnico": 89, 
"contratado": False},
{"id": "C07", "grupo": "Grupo_2", "experiencia_anos": 6, "puntaje_tecnico": 92, 
"contratado": True},
{"id": "C08", "grupo": "Grupo_2", "experiencia_anos": 4, "puntaje_tecnico": 85, 
"contratado": False},
{"id": "C09", "grupo": "Grupo_2", "experiencia_anos": -1, "puntaje_tecnico": 80, 
"contratado": False},
{"id": "C10", "grupo": "Grupo_2", "experiencia_anos": 5, "puntaje_tecnico": None, 
"contratado": False},
{"id": "C11", "grupo": "Grupo_2", "experiencia_anos": 4, "puntaje_tecnico": 84, 
"contratado": False}
]

# 1. creamos listas vacias para validar la informacion
validos = []
invalidos = []

def determinar_validez_candidato(candidato):
    # validos: candidatos con datos correctos.
    # invalidos: candidatos con datos incorrectos o faltantes.
    if (candidato["experiencia_anos"] < 0 or
         candidato["puntaje_tecnico"] is None) :
       validez = False
    else:
        validez = True
    return validez

def medir_equidad_por_grupo(grupo): 
    # 2. Medir equidad por grupo
    promedio = sum(c["puntaje_tecnico"] for c in grupo) / len(grupo)
    contratados = sum(1 for c in grupo if c["contratado"])
    tasa = (contratados / len(grupo)) * 100
    return {
        "promedio": promedio, 
        "tasa": tasa
    }

def activar_alerta_etica(resultado_g1, resultado_g2):
    # 3 ALERTA ETICA
    diferencia_contratacion = abs(
        resultado_g1["tasa"] - resultado_g2["tasa"]
    )

    diferencia_tecnica = abs(
        resultado_g1["promedio"] - resultado_g2["promedio"]
    )
    return {
       "diferencia_contratacion": diferencia_contratacion,
       "diferencia_tecnica": diferencia_tecnica
    }


# Se esta llenando la lista vacia       
for candidato in candidatos :

    valido = determinar_validez_candidato(candidato)
    if valido:
       validos.append(candidato)
    else:
       invalidos.append(candidato)

# 1.5. Mostramos los resultados
print("total de candidatos:", len(candidatos))
print("candidatos validos:", len(validos))
print("camdidatos invalidos:", len(invalidos))


# 2. Medir equidad por grupo
grupo_1 = []
grupo_2 = []

    # 2.1. Metemos a cada candidato al grupo que corresponde
for candidato in validos:

    # 2.2. comprobamos
  if candidato["grupo"] == "Grupo_1":
    grupo_1.append(candidato)

    # 2.3. gusdamos
else :
    grupo_2.append (candidato)

# 2.4. calcular el promedio técnico
resultado_grupo_1 = medir_equidad_por_grupo(grupo_1) 
resultado_grupo_2 = medir_equidad_por_grupo(grupo_2) 

# MOSTRAR RESULTADOS

print("\nRESULTADOS POR GRUPO")

print("Grupo 1:")
print("Promedio tecnico:", resultado_grupo_1["promedio"])
print("Tasa de contratacion:", resultado_grupo_1["tasa"], "%")

print("Grupo 2:")
print("Promedio tecnico:", resultado_grupo_2["promedio"])
print("Tasa de contratacion:", resultado_grupo_2["tasa"], "%")



# alerta etica

alerta_etica = activar_alerta_etica(
   resultado_grupo_1,
   resultado_grupo_2
)

print("\nDIFERENCIAS")
print("Diferencia en contratacion:", alerta_etica["diferencia_contratacion"], "puntos porcentuales")
print("Diferencia tecnica:", alerta_etica["diferencia_tecnica"], "puntos")

if alerta_etica["diferencia_contratacion"] > 20 and alerta_etica["diferencia_tecnica"] <= 10:

    print("\nALERTA ETICA: Posible desigualdad en la contratacion")

else:
    print("\nNo se activa la alerta etica")
