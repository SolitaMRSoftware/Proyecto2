def analisis_intervenciones(lista_datos):

    """Procesa una lista de registros de intervenciones y devuelve un resumen por unidad, acumulando el total de intervenciones y la cantidad de registros válidos considerados
    
    Reglas:

    -Sólo se consideran registros con estado válido
    -Las intervenciones deben ser mayores a 0
    -El tipo debe ser "media" o "mayor"
    -Los registros con clave faltante se ignoran

    Estructura de salida:
    {
       "Unidad": {
           "total intervenciones": int,
           "registros contados": int
       }
    }
    """
    
    if not lista_datos:
        return {}
    
    resumen_intervenciones = {}


    for i in lista_datos:

        if "unidad" not in i or "intervenciones" not in i or "tipo" not in i or "estado" not in i:
            continue

        #registros válidos
        if i["estado"] == "valido" and i["intervenciones"] > 0 and (i["tipo"] == "media" or i["tipo"] == "mayor"):
            

            unidad = i["unidad"]
            intervenciones = i["intervenciones"]

            if unidad not in resumen_intervenciones:

                resumen_intervenciones[unidad] = {"total intervenciones" : intervenciones,
                                                  "registros contados": 1}
            else:
                resumen_intervenciones[unidad]["total intervenciones"] += intervenciones
                resumen_intervenciones[unidad]["registros contados"] += 1

    return resumen_intervenciones



intervenciones_diarias = [
    {"unidad": "Logística", "intervenciones": 3, "tipo": "media", "estado": "valido"},
    {"unidad": "IT", "intervenciones": 1, "tipo": "menor", "estado": "valido"},
    {"unidad": "Logística", "intervenciones": 2, "tipo": "mayor", "estado": "valido"},
    {"unidad": "RRHH", "intervenciones": 1, "tipo": "media", "estado": "invalido"},
    {"unidad": "IT", "intervenciones": 4, "tipo": "mayor", "estado": "valido"},
    {"unidad": "IT", "intervenciones": 2, "tipo": "media", "estado": "valido"},
]

resumen_final = analisis_intervenciones(intervenciones_diarias)
print(resumen_final)