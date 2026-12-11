
herramientas = {
'H001': ['taladro percutor', 'electrica', 'taladro', 'bosch', 'Alemania', True],
'H002': ['Martillo carpintero', 'manual', 'martillo', 'stanley', 'USA',False],
'H003': ['Sierra circular', 'electrica', 'sierra', 'DeWalt', 'USA',True],
'H004': ['Nivel laser', 'medicion', 'nivel', 'Leica', 'Suiza',True],
'H005': ['juego llaves', 'manual', 'llave', 'tramontina', 'Brasil',False],
'H006': ['Lijadora Orbital ', 'electrica', 'lijadora', 'makita', 'japon',True],
}
bodega = {
'H001':[89990, 8],
'H002':[12990, 15],
'H003':[149990, 3],
'H004':[199990, 0],
'H005':[34990, 6],
'H006':[79990, 4],
}


def leer_opciones():
    while True:
        try:
            opcion=int(input('ingrese su opcion'))
            if 1 <= opcion <= 6 :
                return opcion
            else:
                print('opcion invalida , intente de nuevo')
        except ValueError:
            print('seleccione una opcion valida')


def validar_texto(texto):
    if texto.strip() != '':
        return texto.strip().upper()

def unidades_categoria(herramientas , bodega, categoria):
    for categoria in herramientas.len():
        return print((bodega[categoria]))

def pedir_categoria():
    while True:
        categoria = input('ingrese categoria')
        if validar_texto(categoria):
            return categoria
        unidades_categoria(categoria)


def validar_precio():
    while True:
        try:
            p_min = int(input('ingrese valor minimo'))
            p_max = int(input('ingrese valor maximo'))
            if p_min == 0 or p_max == 0:
                print()
        except: TypeError






def validar_codigo(codigo):
    if codigo.strip == '':
        return False
    else:
        return codigo

def validar_nombre(nombre):
    if nombre.strip == '':
        return False
    else:
        return nombre

def validar_categoria(categoria):
    if categoria.strip == '':
        return False
    else:
        return categoria
    
def validar_subcategoria(subcategoria):
    if subcategoria.strip == '':
        return False
    else:
        return subcategoria
    
def validar_marca(marca):
    if marca.strip == '':
        return False
    else:
        return marca
    
def validar_pais(pais_origen):
    if pais_origen.strip == '':
        return False
    else:
        return pais_origen
    
def validar_electrica(es_electrica):
    if es_electrica.strip() != 's' or  'n':
        print('error , por favor ingrese s/n')
    else:
        if es_electrica.strip() == 's':
            es_electrica = True
            return True
        else:
            es_electrica = False
            return False
    
def validar_precio(precio):
    if precio > 0:
        return precio
    else:
        return False
def validar_unidades(unidades):
    if unidades > 0:
        return unidades
    else:
        return False
def agregar_herramienta(herramientas, bodega, codigo, nombre,categoria,subcategoria, marca, pais_origen, es_electrica,precio,unidades):
    if codigo in herramientas:
        print('ese codigo ya esta en uso')
    else:
        herramientas.append({codigo: [nombre , categoria,subcategoria,marca,pais_origen,es_electrica]})
        bodega.append( {codigo: [precio, unidades]})
        return print('herramienta agregada')
def eliminar_herramienta(codigo):
    herramientas[codigo].remove
    bodega[codigo].remove

    
while True:
    print('''================Menu principal=================
          ||1-Unidades por categoria                      ||
          ||2-Busqueda de herramientas por rango de precio||
          ||3-Actualizar precio de herramienta            ||
          ||4-Agregar herramienta                         ||
          ||5-Eliminar herramienta                        ||
          ||6-Salir                                       ||
          
          
          
          
          ''')
    leer_opciones( )
    if opcion == 1:
        pedir_categoria()
        unidades_categoria()
    elif opcion == 4:
        try:
            codigo = input('ingrese codigo')
            validar_codigo(codigo)
            nombre = input('ingrese nombre')
            validar_nombre(nombre)
            categoria = input('ingrese categoria')
            validar_categoria(categoria)
            subcategoria = input ('ingrese subcategoria')
            validar_subcategoria(subcategoria)
            marca = input('ingrese marca')
            validar_marca(marca)
            pais_origen = input('ingrese pais de origen')
            validar_pais(pais_origen)
            es_electrica = input('la herramienta es electrica? s/n').lower
            validar_electrica
            precio = int(input('ingrese precio'))
            validar_precio(precio)
            unidades = int(input('ingrese cantidad de unidades'))
            validar_unidades(unidades)
            agregar_herramienta(codigo, nombre, categoria, subcategoria,marca,pais_origen,es_electrica,precio,unidades)

        except: TypeError
    elif opcion ==5:
        codigo = input('codigo de herramienta a eliminar')
        eliminar_herramienta(codigo)
    elif opcion == 6:
        break
