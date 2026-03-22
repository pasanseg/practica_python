"""
Gestor de tareas desde línea de comandos en Python
Objetivo

El objetivo de esta práctica es desarrollar una aplicación en Python ejecutable desde línea de comandos que permita gestionar tareas almacenadas en un fichero JSON. El programa deberá permitir añadir, listar, completar, eliminar tareas y mostrar estadísticas sobre ellas.

Esta práctica permite trabajar los siguientes conceptos:

condicionales
bucles
listas
diccionarios
lectura y escritura de ficheros
manejo de JSON
uso de la librería argparse
modularización mediante funciones
uso de librerías estándar

No está permitido el uso de programación orientada a objetos.

Descripción del programa

Se debe desarrollar un programa llamado:

tareas.py

El programa gestionará tareas almacenadas en el fichero:

tareas.json

Cada tarea tendrá la siguiente estructura:

{
    "id": 1,
    "titulo": "Estudiar Python",
    "completada": false
}

El fichero contendrá una lista de tareas.

Ejemplo:

[
    {
        "id": 1,
        "titulo": "Estudiar Python",
        "completada": false
    }
]
Funcionalidades obligatorias
1. Crear fichero automáticamente si no existe

Si el fichero tareas.json no existe:

El programa debe crearlo automáticamente con el contenido:

[]
2. Añadir tarea

Ejemplo de ejecución:

python tareas.py --add "Comprar pan"

El programa debe:

añadir la tarea al fichero JSON
asignar un identificador único incremental
marcar la tarea como no completada

Salida esperada:

Tarea añadida correctamente
3. Listar tareas

Ejemplo:

python tareas.py --list

Salida esperada:

1 - Comprar pan [pendiente]
2 - Estudiar Python [completada]
4. Marcar tarea como completada

Ejemplo:

python tareas.py --done 1

El programa debe:

buscar la tarea por id
modificar su estado a completada
guardar cambios en el fichero JSON

Si la tarea no existe:

Error: tarea no encontrada
5. Eliminar tarea

Ejemplo:

python tareas.py --delete 2

El programa debe:

eliminar la tarea indicada
guardar cambios en el fichero JSON

Si la tarea no existe:

Error: tarea no encontrada
6. Mostrar estadísticas

Ejemplo:

python tareas.py --stats

Salida esperada:

Total tareas: 5
Completadas: 2
Pendientes: 3
Porcentaje completado: 40%
Requisitos técnicos obligatorios

El programa debe utilizar las siguientes librerías estándar:

import json
import argparse
import os
Uso obligatorio de funciones

El programa debe estar estructurado al menos con las siguientes funciones:

leer_tareas()
guardar_tareas()
añadir_tarea()
listar_tareas()
completar_tarea()
eliminar_tarea()
mostrar_estadisticas()

No se permite escribir todo el programa dentro del bloque principal.

Uso obligatorio de argparse

El programa debe aceptar los siguientes argumentos:

--add
--list
--done
--delete
--stats

Ejemplo de implementación esperada:

parser = argparse.ArgumentParser()

parser.add_argument("--add", type=str)
parser.add_argument("--list", action="store_true")
parser.add_argument("--done", type=int)
parser.add_argument("--delete", type=int)
parser.add_argument("--stats", action="store_true")

args = parser.parse_args()
Restricciones

No está permitido utilizar:

clases
programación orientada a objetos
bases de datos
librerías externas

Solo pueden utilizarse librerías estándar de Python.

Mejora opcional (para subir nota)

Implementar las siguientes funcionalidades adicionales:

Filtrar tareas pendientes

Ejemplo:

python tareas.py --pending

Salida:

1 - Comprar pan
3 - Hacer ejercicio
Filtrar tareas completadas

Ejemplo:

python tareas.py --completed

Salida:

2 - Estudiar Python
Exportar tareas a fichero de texto

Ejemplo:

python tareas.py --export informe.txt

Debe generar un fichero con el contenido:

1 - Comprar pan [pendiente]
2 - Estudiar Python [completada]
Mejora opcional avanzada

Evitar tareas duplicadas.

Si el usuario intenta añadir una tarea que ya existe:

python tareas.py --add "Comprar pan"

Salida esperada:

Error: la tarea ya existe
Entrega esperada

El alumno debe entregar:

tareas.py
tareas.json

El programa debe ejecutarse correctamente desde línea de comandos y mantener persistencia de datos entre ejecuciones.
"""



import json
import os
import argparse

def leer_tareas():
    if not os.path.exists("tareas.json"):
        with open("tareas.json", "w") as f:
            json.dump([], f)
    with open ("tareas.json", "r") as f:
        return json.load(f)

def añadir_tareas(titulo, id):

    tareas = leer_tareas() 
    tarea = {"id":id, "titulo":titulo, "completado":False}
    tareas.append(tarea)
    with open ("tareas.json", "w") as f:
        json.dump(tareas, f)
        
    
"""
CREAR diccionario
d = {"nombre": "Ana", "nota": 7.5}
d = {}
ACCEDER a valores
d["nombre"]
d["nota"]
ACCEDER sin error
d.get("nombre")
d.get("edad")
d.get("edad", 0)
AÑADIR o modificar
d["edad"] = 30
d["nota"] = 9.1
"""









        
    

