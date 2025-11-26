import sys

def texto_para_ascii(texto: str) -> str:
    # Converte cada caractere para código ASCII, garantindo que todos são válidos
    ascii_codes = []
    for c in texto:
        code = ord(c)
        if code > 127:
            # substitui caracteres não ASCII por '?'
            # você pode trocar por outro comportamento se quiser
            ascii_codes.append("63")  # '?'
        else:
            ascii_codes.append(str(code))
    return " ".join(ascii_codes)

def converter_arquivo(arq_in: str, arq_out: str):
    # leitura UTF-8 segura
    with open(arq_in, "r", encoding="utf-8") as f:
        conteudo = f.read()

    ascii_string = texto_para_ascii(conteudo)

    # grava SEM caracteres fora de ASCII
    with open(arq_out, "w", encoding="ascii", errors="strict") as f:
        f.write(ascii_string)

    print(f"Gerado: {arq_out}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python3 encode_text_ascii.py texto.txt codigo_ascii.txt")
        sys.exit(1)

    converter_arquivo(sys.argv[1], sys.argv[2])
