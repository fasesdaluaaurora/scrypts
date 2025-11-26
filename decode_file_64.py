#!/usr/bin/env python3
"""
decode_base64_image.py

Uso:
 1) A partir de um arquivo contendo apenas a Base64:
    python3 decode_base64_image.py entrada.b64 imagem_saida.svg

 2) Se o arquivo de entrada for um "data URL" (ex: data:image/png;base64,AAA...):
    o script remove o prefixo automaticamente.

 3) Ler da entrada padrão (stdin) e escrever em arquivo:
    cat entrada.b64 | python3 decode_base64_image.py - imagem_saida.png

Se o segundo argumento (output) for omitido, o script tentará inferir
a extensão a partir do prefixo data:...;base64, e usará "output_image" como nome.
"""
import sys
import base64
import re
from pathlib import Path

# Uso: python3 decode_file_64.py arquivo_64.txt arquivo.type

def strip_data_url_prefix(s: str):
    # Remove espaços e novas linhas no começo/fim
    s = s.strip()
    # data:[<mediatype>][;base64],<data>
    m = re.match(r'^data:([^;]+);base64,(.+)$', s, flags=re.DOTALL)
    if m:
        mime = m.group(1)
        b64 = m.group(2)
        return b64, mime
    # talvez o prefixo esteja com maiúsculas ou sem mime completo
    m = re.match(r'^data:([^;]+);base64,(.+)$', s, flags=re.IGNORECASE | re.DOTALL)
    if m:
        return m.group(2), m.group(1)
    return s, None

def infer_ext_from_mime(mime: str):
    if not mime:
        return None
    mime = mime.lower()
    if 'svg' in mime:
        return 'svg'
    if 'png' in mime:
        return 'png'
    if 'jpeg' in mime or 'jpg' in mime:
        return 'jpg'
    if 'gif' in mime:
        return 'gif'
    if 'webp' in mime:
        return 'webp'
    return None

def main():
    if len(sys.argv) < 2:
        print("Uso: python3 decode_base64_image.py entrada.b64 [saida.ext]")
        print("Ou: cat entrada.b64 | python3 decode_base64_image.py - saida.ext")
        sys.exit(1)

    input_arg = sys.argv[1]
    output_arg = sys.argv[2] if len(sys.argv) > 2 else None

    # Ler conteúdo base64
    if input_arg == '-':
        raw = sys.stdin.read()
        input_name = None
    else:
        p = Path(input_arg)
        if not p.exists():
            print(f"Erro: arquivo de entrada não encontrado: {input_arg}", file=sys.stderr)
            sys.exit(2)
        raw = p.read_text()
        input_name = p.stem

    b64, mime = strip_data_url_prefix(raw)
    # Remover quebras de linha e espaços residuais
    b64 = re.sub(r'\s+', '', b64)

    # Inferir saída se não foi passada
    if not output_arg:
        ext = infer_ext_from_mime(mime)
        if ext:
            output_arg = f"{input_name or 'output_image'}.{ext}"
        else:
            output_arg = f"{input_name or 'output_image'}.bin"

    out_path = Path(output_arg)

    try:
        decoded = base64.b64decode(b64)
    except Exception as e:
        print("Erro ao decodificar base64:", e, file=sys.stderr)
        sys.exit(3)

    out_path.write_bytes(decoded)
    print(f"Arquivo escrito: {out_path.resolve()}")

if __name__ == "__main__":
    main()
