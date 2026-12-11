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
            return opcion
        except ValueError:
            print















while True:
    print('''================Menu principal=================
          ||1-Unidades por categoria                      ||
          ||2-Busqueda de herramientas por rango de precio||
          ||3-Actualizar precio de herramienta            ||
          ||4-Agregar herramienta                         ||
          ||5-Eliminar herramienta                        ||
          ||6-Salir                                       ||
          
          
          
          
          ''')
    