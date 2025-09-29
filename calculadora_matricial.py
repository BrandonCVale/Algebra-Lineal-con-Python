import numpy as np
import sympy as sym


def numero_matrices():
    while True:
        try:
            num_matrices = int(input('¿Cuántas matrices utilizarás?\n'))
            if num_matrices <= 0:
                print('Por favor, ingresa un número válido mayor que cero.')
            else:
                return num_matrices
        except ValueError:
            print('Por favor, ingresa un número entero válido.')


def recoger_mat():
    matrices = []
    num_matrices = numero_matrices()

    for num_matriz in range(1, num_matrices + 1):
        print(f'\n--- Matriz {num_matriz} ---')
        while True:
            try:
                filas = int(input('Número de filas: '))
                columnas = int(input('Número de columnas: '))
                if filas <= 0 or columnas <= 0:
                    print('Por favor, ingresa un número válido mayor que cero.')
                else:
                    matrices.append(np.zeros((filas, columnas)))
                    break
            except ValueError:
                print('Por favor, ingresa un número entero válido.')

    return matrices


def rellenar_matriz(matriz):
    print("\nIngresa los elementos de la matriz:")
    for f in range(matriz.shape[0]):
        for c in range(matriz.shape[1]):
            while True:
                try:
                    valor = float(input(f"Elemento ({f + 1},{c + 1}): "))
                    matriz[f, c] = valor
                    break
                except ValueError:
                    print('Por favor, ingresa un valor numérico válido.')


def menu():
    opcion = int(input("""
    Selecciona la opción a realizar:
    1. Suma
    2. Resta
    3. Multiplicación
    4. Potencia
    5. Transpuesta
    6. Gauss-Jordan
    7. Inversa
    8. ¿Es simétrica?
    9. Gauss y Jordan
    """))

    match opcion:
        case 1:
            suma_mat(matrices)
        case 2:
            resta_mat(matrices)
        case 3:
            mult_mat(matrices)
        case 4:
            potencia(matrices)
        case 5:
            transpuesta(matrices)
        case 6:
            gauss_jordan(matrices)
        case 7:
            inversa_mat(matrices)
        case 8:
            es_simetrica(matrices)
        case 9:
            gauss_y_jordan(matrices)
        case _:
            print('Opción inválida')


def suma_mat(lista_matrices):
    try:
        suma = np.zeros_like(lista_matrices[0])
        for m in lista_matrices:
            suma += m
        print("\n--- Resultado de la suma ---")
        print(suma)
        print("-" * 40)
    except ValueError:
        print('Error al sumar las matrices')


def resta_mat(lista_matrices):
    try:
        resta = lista_matrices[0].copy()
        for m in lista_matrices[1:]:
            resta -= m
        print("\n--- Resultado de la resta ---")
        print(resta)
        print("-" * 40)
    except ValueError:
        print('Error al restar las matrices')


def mult_mat(lista_matrices):
    try:
        mult = lista_matrices[0]
        for m in lista_matrices[1:]:
            mult = np.matmul(mult, m)
        print("\n--- Resultado de la multiplicación ---")
        print(mult)
        print("-" * 40)
    except ValueError:
        print('Error al multiplicar las matrices')


def potencia(lista_matrices):
    try:
        pot = int(input('Ingresa el número de la potencia: '))
        for i, m in enumerate(lista_matrices, 1):
            pot_matriz = np.linalg.matrix_power(m, pot)
            print(f"\n--- Potencia de la matriz {i} ---")
            print(pot_matriz)
            print("-" * 40)
    except ValueError:
        print('Error en el cálculo de la potencia')


def transpuesta(lista_matrices):
    try:
        for i, m in enumerate(lista_matrices, 1):
            trans = np.transpose(m)
            print(f"\n--- Transpuesta de la matriz {i} ---")
            print(trans)
            print("-" * 40)
    except ValueError:
        print('Error en calcular la transpuesta')


def gauss_jordan(lista_matrices):
    try:
        matrices_sym = [sym.Matrix(m) for m in lista_matrices]
        for i, m in enumerate(matrices_sym, 1):
            rref_m = m.rref()[0]
            print(f"\n--- Gauss-Jordan de la matriz {i} ---")
            sym.pprint(rref_m)
            print("-" * 40)
    except ValueError:
        print('Error al aplicar Gauss-Jordan')


def inversa_mat(lista_matrices):
    try:
        for i, m in enumerate(lista_matrices, 1):
            inv = np.linalg.inv(m)
            print(f"\n--- Inversa de la matriz {i} ---")
            print(inv)
            print("-" * 40)
    except ValueError:
        print('Error al calcular la inversa')


def gauss_y_jordan(lista_matrices):
    try:
        mat_sym = [sym.Matrix(m) for m in lista_matrices]
        for i, m in enumerate(mat_sym, 1):
            lu = m.LUdecomposition()
            print(f"\n--- Gauss y Jordan (LU) de la matriz {i} ---")
            sym.pprint(lu)
            print("-" * 40)
    except ValueError:
        print('Error al calcular Gauss y Jordan')


def es_simetrica(lista_matrices):
    try:
        sym_mat = [sym.Matrix(m) for m in lista_matrices]
        for i, m in enumerate(sym_mat, 1):
            print(f"\n--- Simetría de la matriz {i} ---")
            print("¿Es simétrica?:", m.is_symmetric())
            print("-" * 40)
    except ValueError:
        print('Error al detectar la simetría')


def realizar_operacion(matrices):
    try:
        while True:
            menu()
            continuar = input(
                "\n¿Deseas realizar otra operación con las mismas matrices? (S/N): "
            ).strip().lower()
            if continuar != 's':
                break
    except ValueError:
        print('Error al intentar una nueva opción')


if __name__ == "__main__":
    matrices = recoger_mat()
    for i, matriz in enumerate(matrices, 1):
        print(f'\nRellenando matriz {i}:')
        rellenar_matriz(matriz)
        print(f'Matriz {i}:\n{matriz}')
    realizar_operacion(matrices)
