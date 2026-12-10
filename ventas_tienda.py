import csv
from pathlib import Path


def procesar_archivo(ruta):
    filas = []
    precios = []
    ventas = 0
    unidades = 0
    total = 0.0

    with open(ruta, encoding='utf-8-sig', newline='') as archivo:
        for registro in csv.DictReader(archivo):
            precio = float(registro['precio'])
            cantidad = int(registro['cantidad'])
            subtotal = precio * cantidad

            ventas += 1
            unidades += cantidad
            total += subtotal
            precios.append(precio)
            filas.append([registro['id_venta'], registro['producto'],
                          registro['categoria'], f'{precio:,.2f}',
                          cantidad, f'{subtotal:,.2f}'])

    resumen = [
        ['Total de registros', f'{ventas:,}'],
        ['Unidades vendidas', f'{unidades:,}'],
        ['Importe de ventas', f'{total:,.2f}'],
        ['Precio promedio', f'{sum(precios) / ventas:,.2f}' if ventas else 'Sin datos'],
        ['Precio mínimo', f'{min(precios):,.2f}' if precios else 'Sin datos'],
        ['Precio máximo', f'{max(precios):,.2f}' if precios else 'Sin datos']
    ]
    return filas, resumen


def main():
    from prettytable import PrettyTable

    ruta = Path(__file__).with_name('ventas.csv')
    filas, resumen = procesar_archivo(ruta)

    detalle = PrettyTable(['ID', 'Producto', 'Categoría', 'Precio', 'Cantidad', 'Subtotal'])
    detalle.align['Producto'] = 'l'
    detalle.align['Categoría'] = 'l'
    detalle.align['Precio'] = 'r'
    detalle.align['Subtotal'] = 'r'
    detalle.add_rows(filas)

    resultados = PrettyTable(['Concepto', 'Resultado'])
    resultados.align['Concepto'] = 'l'
    resultados.align['Resultado'] = 'r'
    resultados.add_rows(resumen)

    print('ANÁLISIS DE VENTAS DE LA TIENDA')
    print('Germayoli Peguero - 26-MISN-2-001')
    print(detalle)
    print('\nRESULTADOS DEL ANÁLISIS')
    print(resultados)


if __name__ == '__main__':
    main()
