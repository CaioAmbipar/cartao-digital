"""
Gera (ou regenera) o arquivo qr-code.png a partir da URL final da sua página
no GitHub Pages.

Como usar:
1. Instale a biblioteca (uma única vez):
     pip install qrcode[pil]
2. Edite a variável URL abaixo com o endereço real do seu GitHub Pages,
   por exemplo:
     https://SEU-USUARIO.github.io/cartao-digital/
3. Rode:
     python gerar_qrcode.py
4. O arquivo qr-code.png será criado/atualizado na mesma pasta.

Não depende de nenhum serviço online, é 100% gratuito e roda no seu
computador (Windows, Mac ou Linux, com Python instalado).
"""

import qrcode

# <-- EDITE AQUI: coloque a URL final da sua página no GitHub Pages
URL = "https://caioambipar.github.io/cartao-digital/"

qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=20,
    border=4,
)
qr.add_data(URL)
qr.make(fit=True)

img = qr.make_image(fill_color="#0b3d2e", back_color="white")
img.save("qr-code.png")

print(f"QR Code gerado com sucesso para: {URL}")
print("Arquivo salvo como qr-code.png")
