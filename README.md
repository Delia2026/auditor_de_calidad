
# ⚖️ Sistema de Validación de Candidatos y Medición de Equidad en la Contratación

> **Proyecto de programación en Python**
>
> Herramienta para validar datos de candidatos, analizar indicadores de contratación y detectar posibles desigualdades entre grupos mediante un sistema de alerta ética.

---

## 📌 1. Descripción del proyecto

Este proyecto consiste en el desarrollo de un programa en **Python** que permite validar la información de candidatos en un proceso de selección laboral, medir la equidad en la contratación entre dos grupos y detectar posibles desigualdades mediante una alerta ética.

El programa analiza tres aspectos fundamentales:

- 📊 Los años de experiencia laboral.
- 📝 Los puntajes obtenidos en las evaluaciones técnicas.
- ✅ El estado de contratación de cada candidato.

**Objetivo principal:** identificar posibles diferencias entre grupos y contribuir a que los procesos de selección sean más transparentes, responsables y equitativos.

---

## 🎯 2. Objetivos

El sistema tiene los siguientes objetivos:

1. Validar los datos introducidos de cada candidato.
2. Identificar candidatos con información incorrecta o faltante.
3. Clasificar a los candidatos válidos según su grupo.
4. Calcular el promedio del puntaje técnico de cada grupo.
5. Calcular la tasa de contratación de cada grupo.
6. Comparar los resultados y detectar posibles desigualdades.
7. Activar una alerta ética cuando se cumplan determinadas condiciones.

---

## 📥 3. Datos de entrada

El programa utiliza una lista denominada `candidatos`, que contiene **11 registros**.

Cada candidato dispone de los siguientes atributos:

| Campo | Descripción |
|:---|:---|
| `id` | Identificador único del candidato. |
| `grupo` | Grupo al que pertenece el candidato. |
| `experiencia_anos` | Años de experiencia laboral. |
| `puntaje_tecnico` | Calificación obtenida en la evaluación técnica. |
| `contratado` | Indica si el candidato fue contratado (`True` o `False`). |

---

## ⚙️ 4. Funcionamiento del programa

El programa se estructura en **cuatro etapas principales**, que permiten procesar la información y obtener los indicadores de equidad.

### 🔹 Etapa 1. Validación de candidatos

Se crean dos listas vacías:

- `validos`: almacena los candidatos que cumplen las condiciones de validación.
- `invalidos`: almacena los candidatos que presentan datos incorrectos o faltantes.

La función `determinar_validez_candidato(candidato)` comprueba las siguientes condiciones:

- Los años de experiencia no deben ser negativos.
- El puntaje técnico no debe tener un valor `None`.

Si el candidato cumple ambas condiciones, se considera válido y puede participar en el análisis.

### 🔹 Etapa 2. Medición de equidad por grupo

Los candidatos válidos se clasifican en dos grupos:

- **Grupo 1**
- **Grupo 2**

La función `medir_equidad_por_grupo(grupo)` calcula dos indicadores:

**1. Promedio técnico**

Se obtiene sumando los puntajes técnicos de los candidatos y dividiendo el resultado entre el número total de candidatos del grupo.

$$
Promedio = \frac{\sum Puntajes\ técnicos}{Total\ de\ candidatos}
$$

**2. Tasa de contratación**

Se calcula dividiendo el número de candidatos contratados entre el total de candidatos del grupo y multiplicando el resultado por 100.

$$
Tasa = \frac{Contratados}{Total\ de\ candidatos} \times 100
$$

### 🔹 Etapa 3. Comparación de resultados

La función `activar_alerta_etica(resultado_g1, resultado_g2)` compara los resultados obtenidos por ambos grupos.

Para ello:

- Calcula la diferencia entre las tasas de contratación.
- Calcula la diferencia entre los promedios técnicos.
- Utiliza el valor absoluto para obtener diferencias positivas, independientemente de qué grupo tenga el valor más alto.

### 🔹 Etapa 4. Activación de alerta ética

El programa activa una alerta ética cuando se cumplen **simultáneamente** las siguientes condiciones:

| Indicador | Condición |
|:---|:---|
| Diferencia en la tasa de contratación | Superior a 20 puntos porcentuales. |
| Diferencia en el promedio técnico | Igual o inferior a 10 puntos. |

**🚨 Si se cumplen ambas condiciones, el programa muestra:**

```text
ALERTA ETICA: Posible desigualdad en la contratacion
```

**✅ En caso contrario, muestra:**

```text
No se activa la alerta etica
```

---

## 🧩 5. Funciones principales

El programa está organizado en tres funciones principales, cada una con una responsabilidad específica:

| Función | Responsabilidad |
|:---|:---|
| `determinar_validez_candidato()` | Comprueba que los datos del candidato sean válidos. |
| `medir_equidad_por_grupo()` | Calcula el promedio técnico y la tasa de contratación. |
| `activar_alerta_etica()` | Calcula las diferencias entre los dos grupos y determina si se activa la alerta. |

Esta organización permite mantener un código más estructurado, legible y fácil de mantener.

---

## 💻 6. Tecnologías utilizadas

Para el desarrollo del proyecto se han empleado los siguientes recursos:

| Tecnología o concepto | Aplicación en el proyecto |
|:---|:---|
| 🐍 Python | Lenguaje de programación utilizado. |
| Listas y diccionarios | Almacenamiento y organización de los candidatos. |
| `if`, `else` y `for` | Estructuras de control y recorridos de datos. |
| Funciones | Modularización y reutilización del código. |
| Operaciones matemáticas | Sumas, divisiones, porcentajes y valores absolutos. |

---

## ⚠️ 7. Consideraciones y limitaciones

Es importante tener en cuenta los siguientes aspectos del funcionamiento del sistema:

- Los candidatos con experiencia negativa o puntaje técnico faltante se consideran inválidos.
- Los candidatos inválidos no participan en los cálculos de equidad.
- Los resultados dependen directamente de la calidad y precisión de los datos introducidos.
- La alerta ética constituye un indicador inicial y no demuestra por sí sola que exista discriminación.
- Para realizar una evaluación más completa es necesario analizar otros factores del proceso de selección.

> **Nota importante:** la herramienta sirve como apoyo para identificar posibles diferencias estadísticas, pero no sustituye una auditoría de equidad ni un análisis completo del proceso de contratación.

---

## 🏁 8. Conclusión

Este proyecto permite aplicar diferentes conceptos de programación en Python al análisis de información relacionada con los procesos de selección laboral.

Mediante la validación de datos, el cálculo de indicadores y la comparación de resultados entre grupos, se busca identificar posibles diferencias en las oportunidades de contratación.

En definitiva, el programa representa una **herramienta básica de apoyo para promover procesos de selección más transparentes, responsables y equitativos**, demostrando cómo la programación puede contribuir a detectar posibles desigualdades y fomentar una toma de decisiones más consciente.

---

<div align="center">

**⚖️ TRANSPARENCIA · EQUIDAD · RESPONSABILIDAD**

*La tecnología también puede contribuir a construir procesos de selección más justos.*

</div>
