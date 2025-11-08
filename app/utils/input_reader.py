def read_float(message: str) -> float:
    """Lee un número float de la consola, validando errores."""
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Valor inválido. Intenta de nuevo.")
