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
                return 
            else:
                print('opcion invalida , intente de nuevo')
        except ValueError:
            print('seleccione una opcion valida')


def validar_texto(texto):
    return texto.strip().lower() != ''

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


def busqueda_precio(herramientas , bodega , p_min , p_max):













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
