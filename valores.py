def numero(texto, minimo=1):
    partes = texto.strip().replace(",", ".").split(".")

    if len(partes) > 2 or len(partes[0]) > 9:
        raise ValueError("Valor inválido.")

    for parte in partes:
        if not parte.isdecimal() or len(parte) > 9:
            raise ValueError("Use um valor como 25,90.")

    valor = int(partes[0]) * 100

    if len(partes) == 2:
        if len(partes[1]) > 2:
            raise ValueError("Use até duas casas decimais.")

        valor += int(partes[1].ljust(2, "0"))

    if valor < minimo:
        raise ValueError("Valor abaixo do mínimo.")

    return valor


def decimal(valor):
    sinal = "-" if valor < 0 else ""
    valor = abs(valor)

    return f"{sinal}{valor // 100},{valor % 100:02d}"


def dinheiro(valor):
    return "R$ " + decimal(valor)