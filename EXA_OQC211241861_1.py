
libros={
    "L001":{"titulo":"Sombras del Sur","autor":"A. Rojas", "genero":"novela", "año":2019, "editorial":"AndesPress", "es_novedad":False} ,
    "L002":{"titulo":"Python en Ruta", "autor":"M. Diaz", "genero":"tecnología", "año":2023, "editorial":"CodeBooks", "es_novedad":True} ,
    "L003":{"titulo":"Mar y Viento", "autor":"C. Silva", "genero":"poesía", "año":2017, "editorial":"Litoral", "es_novedad":False} ,
    "L004":{"titulo":"Historia Breve", "autor":"J. Pérez", "genero":"historia", "año":2015, "editorial":"Cronos", "es_novedad":False} ,
    "L005":{"titulo":"Mundos Lejanos", "autor":"L. Torres", "genero":"ciencia ficción", "año":2021, "editorial":"Orión", "es_novedad":True} ,
    "L006":{"titulo":"Cocina Simple", "autor":"R. Soto", "genero":"cocina", "año":2018, "editorial":"Sabores", "es_novedad":False} ,
}

prestamos={
    "L001":{"precio_multa": 500, "copias":4},
    "L002": {"precio_multa":700, "copias":0},
    "L003": {"precio_multa":300, "copias":10},
    "L004": {"precio_multa":400, "copias":2},
    "L005": {"precio_multa":600, "copias":1},
    "L006": {"precio_multa":350, "copias":6},
}

def leer_opcion():
    
    while True:
        try:
            leer_op=int(input("ingrese el servicio a usar: "))
            if 1<=leer_op<=6:
                return leer_op
            
            else:
                print("ingrese un numero dentro de las opciones")
        except ValueError:
            print("ingrese una opcion valida")

def ver_menu():
    print()
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Copias por género")
    print("2. Búsqueda de libros por rango de multa")
    print("3. Actualizar multa de libro")
    print("4. Agregar libro")
    print("5. Eliminar libro")
    print("6. Salir")
    print("=====================================")


def copias_gerenero(busqueda_genero):
    cantidad=0
    busqueda=""
    can=0
    for llave,busqueda in libros.items():
        bus
        if busqueda["genero"] ==busqueda_genero:
            can=prestamos[llave]
            cantidad+=can["copias"]
        else:
            continue
    
    if cantidad>0:
        print(f"El total de copias disponibles es: {cantidad}")
    else:
        print("no se encotraro coincidencias")
    
def busqueda_de_multa(multa_min,munlta_max):
    libr=""
    try:
        for llave,valor in prestamos.items():
            val=valor["precio_multa"]
            if multa_min<=val<=munlta_max:
                rango=libros[llave]
                libr+=f"{rango["titulo"]} -- {llave},"
            else:
                print()
        
        if libr != "":
            print(f"Los Libros encontrados son: {libr}")
        else:
            print("no hay coincidencias")
    except ValueError:
        print("valor ingresado invalido")

busqueda=int(input("ingresa el genero:  "))
n=int(input("ingresa el genero:  "))
busqueda_de_multa(busqueda,n)