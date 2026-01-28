# Proyecto 2 - Procesamiento de datos

Este proyecto está desarrollado en Python. **Procesa una lista de registros de intervenciones. **
    
## Funcionalidad principal

- Solo se consideran los registros:
  - Con estado "valido"
  - Las intervenciones deben ser mayores a 0
  - El tipo debe ser "media" o "mayor"
  - Los registros con clave faltante se ignoran


- Retorna:
  - Un diccionario con un resumen por unidad, acumulando el total de intervenciones y la cantidad de registros válidos considerados.


## Estructura de salida:
    {
       "Unidad": {
           "total intervenciones": int,
           "registros contados": int
       }
    }

## Ejemplo de uso

```python

# Crear un archivo nuevo en la misma carpeta, por ejemplo test.py
from procesamientos_datos.py import analisis_intervenciones


intervenciones_diarias = [
    {"unidad": "Logística", "intervenciones": 3, "tipo": "media", "estado": "valido"},
    {"unidad": "IT", "intervenciones": 1, "tipo": "menor", "estado": "valido"},
    {"unidad": "Logística", "intervenciones": 2, "tipo": "mayor", "estado": "valido"},
    {"unidad": "RRHH", "intervenciones": 1, "tipo": "media", "estado": "invalido"},
    {"unidad": "IT", "intervenciones": 4, "tipo": "mayor", "estado": "valido"},
    {"unidad": "IT", "intervenciones": 2, "tipo": "media", "estado": "valido"},
]

resumen = analisis_intervenciones(intervenciones_diarias)
print(resumen)  # Salida esperada  {'Logística': {'total intervenciones': 5, 'registros contados': 2}, 'IT': {'total intervenciones': 6, 'registros contados': 2}}

```

