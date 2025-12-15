class OperadorInvalidoError(Exception):
    pass

def calcular(operacion):
    try:
        # Quitar espacios extra
        operacion = operacion.replace(" ", "")

        # Buscar operador
        for op in ["+", "-", "*", "/"]:
            if op in operacion:
                num1_str, num2_str = operacion.split(op)
                operador = op
                break
        else:
            raise OperadorInvalidoError("Operador inválido ----->    + - * /")

        num1 = float(num1_str)
        num2 = float(num2_str)

        if operador == "+":
            return num1 + num2
        elif operador == "-":
            return num1 - num2
        elif operador == "*":
            return num1 * num2
        elif operador == "/":
            if num2 == 0:
                raise ZeroDivisionError
            return num1 / num2

    except ValueError:
        print("Error: valores inválidos")
    except ZeroDivisionError:
        print("Error: Indeterminado")
    except OperadorInvalidoError as e:
        print("Error:", e)

# -------- Main--------
historial = []

print("**********CALCULADORA*************")

while True:
    entrada = input(">>> ")

    if entrada.lower() == "salir":
        break

    resultado = calcular(entrada)

    if resultado is not None:
        print("Resultado:", resultado)
        historial.append(f"{entrada} = {resultado}")

print("\n HISTORIAL DE USO")
for h in historial:
    print(h)