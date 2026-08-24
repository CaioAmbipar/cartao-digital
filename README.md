# Cartão Digital — Caio

Cartão digital profissional, 100% estático e gratuito, feito para ser publicado
no **GitHub Pages** (sem custo, sem assinatura, sem banco de dados, sem backend).

Ao escanear o QR Code, a pessoa abre esta página no celular com seu cartão de
contato, botões de WhatsApp/E-mail/LinkedIn e o link da apresentação
institucional em PDF.

---

## 🟡 Preciso de você

Tudo abaixo já está pronto para funcionar com placeholders. Só é
**indispensável** que você me informe (ou edite diretamente nos arquivos)
o seguinte para o cartão ficar 100% funcional:

1. ~~Nome, sobrenome e telefone/WhatsApp~~ — já preenchidos: **Caio
   Oliveira**, `+55 11 9 9227-0074` (usado tanto para o botão "Salvar
   contato" quanto para o botão WhatsApp).
2. ~~Nome de usuário e nome do repositório no GitHub~~ — já definidos:
   usuário `CaioAmbipar`, repositório `cartao-digital`. A URL final já está
   configurada em todo o projeto:
   `https://caioambipar.github.io/cartao-digital/`
3. ~~PDF da apresentação institucional~~ — já substituído pelo arquivo real
   que você enviou (`Fluxo de Implantação e Atendimento ao Cliente`).
4. ~~Cargo~~ — já preenchido: **Gestão da Qualidade**.
5. ~~Foto de perfil~~ — já adicionada em `assets/foto-perfil.jpg` e configurada.

O único campo realmente opcional que ainda falta é a **URL do LinkedIn**
(o botão fica oculto até você preencher — não é obrigatório para publicar).

Tudo o que não for indispensável já está com um valor de exemplo ou vazio,
claramente marcado no código com comentários `<-- EDITE AQUI`.

---

## 📁 Estrutura de arquivos

```
cartao-digital/
├── index.html                       → página do cartão digital
├── contato.vcf                      → arquivo de contato (vCard)
├── apresentacao-institucional.pdf   → PDF (placeholder — substitua pelo real)
├── qr-code.png                      → QR Code apontando para a página
├── gerar_qrcode.py                  → script para gerar/atualizar o QR Code
├── gerar_vcf.py                     → script para gerar/atualizar o contato.vcf
├── README.md                        → este arquivo
├── .nojekyll                        → evita processamento Jekyll no GitHub Pages
└── assets/
    └── LEIA-ME.txt                  → onde colocar foto/logo
```

---

## 🚀 Publicação no GitHub Pages (o mais simples possível)

1. Crie uma conta gratuita no GitHub (se ainda não tiver): https://github.com
2. Crie um **novo repositório público** chamado exatamente `cartao-digital`
   (na conta `CaioAmbipar`) — o nome precisa ser esse mesmo, porque o QR
   Code já foi gerado apontando para essa URL.
3. Faça upload de **todos os arquivos desta pasta** (mantendo a pasta
   `assets`) para esse repositório. Formas mais simples de fazer isso:
   - Pela própria interface web do GitHub: abra o repositório → "Add file" →
     "Upload files" → arraste todos os arquivos e a pasta `assets` → "Commit changes".
   - Ou, se preferir linha de comando:
     ```
     git init
     git add .
     git commit -m "Cartão digital"
     git branch -M main
     git remote add origin https://github.com/CaioAmbipar/cartao-digital.git
     git push -u origin main
     ```
4. No repositório, vá em **Settings → Pages**.
5. Em "Build and deployment" → "Source", selecione **Deploy from a branch**.
6. Em "Branch", selecione `main` e a pasta `/ (root)` → **Save**.
7. Aguarde 1–2 minutos. A página ficará publicada em:
   ```
   https://caioambipar.github.io/cartao-digital/
   ```
   Essa é exatamente a URL para a qual o `qr-code.png` já foi gerado — não
   é necessário gerar um novo QR Code, a menos que troque o nome de usuário
   ou do repositório no futuro.

Pronto — nenhum servidor, domínio ou plano pago é necessário.

---

## 📄 Como substituir o PDF da apresentação

1. Substitua o arquivo `apresentacao-institucional.pdf` pelo seu PDF real,
   **mantendo exatamente esse nome de arquivo**.
2. Envie o novo arquivo para o repositório (upload pela interface do GitHub,
   ou `git add`, `git commit`, `git push`).
3. Não é necessário alterar nada no `index.html` nem no QR Code — o botão
   "Apresentação institucional" já aponta para esse nome de arquivo.

---

## ✏️ Como atualizar seus dados (nome, cargo, telefone, links...)

Todos os campos editáveis ficam centralizados em **um único lugar**: o
objeto `CONFIG` no início do `<script>` dentro do `index.html`.

1. Abra `index.html` em qualquer editor de texto (inclusive o editor do
   próprio GitHub, clicando no lápis ✏️ do arquivo).
2. Localize o bloco:
   ```js
   const CONFIG = {
     nome: "Caio",
     sobrenome: "Oliveira",
     cargo: "Gestão da Qualidade",
     empresa: "Ambipar Pós Consumo",
     descricao: "",
     whatsapp: "5511992270074",
     email: "caio.dasilva@ambipar.com",
     linkedin: "",
     siteEmpresa: "",
     fotoUrl: "assets/foto-perfil.jpg",
     vcfUrl: "contato.vcf",
     pdfUrl: "apresentacao-institucional.pdf",
     mensagemWhatsapp: "Olá! Vim através do seu cartão digital."
   };
   ```
3. Edite os valores entre aspas. Deixe `""` (vazio) em qualquer campo
   opcional que não queira mostrar — o botão correspondente some
   automaticamente da página.
4. Atualize também o arquivo de contato. A forma mais segura é editar as
   variáveis no topo do script `gerar_vcf.py` (mesmos dados: nome,
   sobrenome, empresa, cargo, telefone, e-mail, LinkedIn, site) e rodar:
   ```
   python gerar_vcf.py
   ```
   Isso regenera o `contato.vcf` já com a formatação correta (evita erros
   de compatibilidade com Android/iPhone). Se preferir, também é possível
   editar `contato.vcf` diretamente em um editor de texto — os campos estão
   nas linhas `N:`, `FN:`, `ORG:`, `TITLE:`, `TEL:`, `EMAIL:` e `URL:`.
5. Envie o(s) arquivo(s) modificado(s) de volta ao repositório. O GitHub
   Pages atualiza a página automaticamente em cerca de 1 minuto — a URL e o
   QR Code continuam os mesmos.

**Foto de perfil:** salve sua foto como `assets/foto-perfil.jpg` (ou ajuste
o caminho em `fotoUrl`). Sem foto, aparecem suas iniciais.

---

## 📱 Como gerar/atualizar o QR Code

O QR Code (`qr-code.png`) já está pronto e apontando para a URL definitiva:
`https://caioambipar.github.io/cartao-digital/`. **Você não precisa gerar
nada agora** — só publicar o site (passo anterior) usando exatamente esse
usuário e esse nome de repositório.

Você só precisará gerar um novo QR Code se, no futuro, trocar o nome de
usuário do GitHub ou o nome do repositório (o que mudaria a URL). Para
isso, o script `gerar_qrcode.py` já está incluído — **100% local, gratuito,
sem serviço online**:

1. Instale a biblioteca (uma única vez, requer Python instalado):
   ```
   pip install qrcode[pil]
   ```
2. Abra `gerar_qrcode.py` e edite a linha `URL = "..."` com a nova URL.
3. Rode:
   ```
   python gerar_qrcode.py
   ```
4. Isso atualiza o arquivo `qr-code.png` na mesma pasta. Envie esse arquivo
   de volta ao repositório para substituir o antigo.

Alternativa sem instalar nada (caso não tenha Python disponível): use um
gerador de QR Code online gratuito e sem assinatura (ex.: sites que geram QR
estático a partir de uma URL, sem necessidade de conta), baixe o PNG e
substitua o arquivo `qr-code.png` no repositório da mesma forma.

Importante: o QR Code aponta para a **URL da página**, não para o PDF ou
para os dados diretamente. Por isso, enquanto a URL do GitHub Pages não
mudar, você pode atualizar o PDF e os dados da página quantas vezes quiser
**sem precisar gerar um novo QR Code**.

---

## ✅ Checklist final — testar no Android e iPhone

Antes de usar o QR Code em reuniões/eventos, teste em ambos os sistemas:

- [ ] A página abre corretamente pelo link do GitHub Pages, no celular
- [ ] O QR Code, ao ser escaneado pela câmera nativa do celular, abre a
      página corretamente (teste em um Android e em um iPhone, se possível)
- [ ] O layout aparece bem formatado na tela do celular (sem cortes, sem
      texto sobrepondo)
- [ ] O botão **"Salvar contato"** abre a tela de "Adicionar contato"
      (iPhone) ou faz o download do `.vcf` e oferece para abrir com o app de
      Contatos (Android)
- [ ] O contato salvo mostra nome, empresa, cargo, telefone e e-mail
      corretos
- [ ] O botão **WhatsApp** abre uma conversa com o número correto
- [ ] O botão **E-mail** abre o app de e-mail com o endereço correto
      preenchido
- [ ] O botão **LinkedIn** abre seu perfil corretamente
- [ ] O botão **Site da empresa** (se preenchido) abre o site correto
- [ ] O botão **"Apresentação institucional"** abre o PDF real (não mais o
      placeholder) direto no celular
- [ ] Ao atualizar o PDF ou os dados e publicar de novo, o QR Code antigo
      continua funcionando (porque a URL não mudou)

---

Qualquer dúvida na publicação ou para eu já preencher os dados que você me
passar (cargo, telefone, LinkedIn etc.) diretamente nos arquivos, é só me
enviar as informações da seção "Preciso de você" acima.
