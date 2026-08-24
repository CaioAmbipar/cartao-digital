"""
Gera (ou regenera) o arquivo contato.vcf com as quebras de linha corretas
(CRLF), garantindo compatibilidade com Android e iPhone.

Como usar:
1. Edite os valores abaixo com seus dados reais.
2. Rode (não precisa instalar nada, usa só Python padrão):
     python gerar_vcf.py
3. O arquivo contato.vcf será criado/atualizado na mesma pasta.

Alternativa: você pode editar o arquivo contato.vcf diretamente em um editor
de texto, mas rodar este script evita erros de formatação do vCard.
"""

nome = "Caio"          # <-- EDITE: seu primeiro nome
sobrenome = "Oliveira" # <-- EDITE: seu sobrenome
empresa = "Ambipar Pós Consumo"  # <-- EDITE: nome da empresa
cargo = "Gestão da Qualidade"  # <-- EDITE: seu cargo
telefone = "+5511992270074"  # <-- EDITE: telefone fixo/celular, formato internacional, ex: +5511987654321
whatsapp = "+5511992270074"  # <-- EDITE: número de WhatsApp, formato internacional, ex: +5511987654321
email = "caio.dasilva@ambipar.com"  # <-- EDITE se necessário
linkedin = ""          # <-- EDITE: URL completa do LinkedIn
site = ""              # <-- EDITE (opcional): site da empresa

linhas = ["BEGIN:VCARD", "VERSION:3.0"]
linhas.append(f"N:{sobrenome};{nome};;;")
nome_completo = (nome + " " + sobrenome).strip()
linhas.append(f"FN:{nome_completo if nome_completo else 'Nome Sobrenome'}")
if empresa:
    linhas.append(f"ORG:{empresa}")
if cargo:
    linhas.append(f"TITLE:{cargo}")
if telefone:
    linhas.append(f"TEL;TYPE=CELL,VOICE:{telefone}")
if whatsapp and whatsapp != telefone:
    linhas.append(f"TEL;TYPE=CELL,VOICE:{whatsapp}")
if email:
    linhas.append(f"EMAIL;TYPE=INTERNET,PREF:{email}")
if linkedin:
    linhas.append(f"URL;TYPE=LinkedIn:{linkedin}")
if site:
    linhas.append(f"URL;TYPE=WORK:{site}")
linhas.append("END:VCARD")

with open("contato.vcf", "wb") as f:
    f.write(("\r\n".join(linhas) + "\r\n").encode("utf-8"))

print("contato.vcf gerado/atualizado com sucesso.")
