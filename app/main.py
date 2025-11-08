from app.menu import show_menu
from app.utils.input_reader import read_float

from app.operations.add import add
from app.operations.subtract import subtract
from app.operations.multiply import multiply
from app.operations.divide import divide


def main():
    while True:
        show_menu()
        option = input("Elige una opción (1-5): ").strip()

        if option == "5":
            print("Saliendo...")
            break

        if option not in {"1", "2", "3", "4"}:
            print("Opción inválida.")
            continue

        a = read_float("Ingresa el primer número: ")
        b = read_float("Ingresa el segundo número: ")

        try:
            if option == "1":
                result = add(a, b)
            elif option == "2":
                result = subtract(a, b)
            elif option == "3":
                result = multiply(a, b)
            else:
                result = divide(a, b)

            print(f"Resultado: {result}")

        except ZeroDivisionError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
