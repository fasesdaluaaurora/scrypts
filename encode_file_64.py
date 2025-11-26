import base64
import sys

# Uso:
# python3 encode_image.py arquivo.type arquivo_64.txt

image_file = sys.argv[1]
output_file = sys.argv[2]

with open(image_file, "rb") as f:
    b64 = base64.b64encode(f.read()).decode()

with open(output_file, "w") as f:
    f.write(b64)

print("Base64 gerada em:", output_file)