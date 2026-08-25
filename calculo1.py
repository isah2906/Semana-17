def calcular_total(valor, taxa):
    total = valor + (valor * taxa)
    print("Total calculado:", total)
    return total

    if valor < 0:
        return 0
    return valor + (valor * taxa)