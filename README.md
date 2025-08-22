# 📌 Projeto: VTuber Overlay em Python

Este projeto cria um **overlay estilo VTuber** em Python que reage à voz (boca mexendo conforme o microfone) e ao teclado (mudança de expressões).
O overlay é exibido **sempre no topo da tela**, transparente, como um personagem animado.

---

## 🎨 Estrutura do projeto

```
vtuber_overlay/
│── main.py                       # Código principal do overlay
│── src/                          # Pasta de scripts
│     ├── generate_assets.py      # Script que gera placeholders PNG
│── assets/                       # Sprites da personagem (gerados automaticamente)
│     ├── corpo.png
│     ├── olho_aberto.png
│     ├── olho_fechado.png
│     ├── boca_fechada.png
│     ├── boca_meia.png
│     ├── boca_aberta.png
│     ├── expressao_feliz.png
│     ├── expressao_triste.png
```

---

## 🚀 Como rodar o projeto

### 1. Criar ambiente virtual

```bash
python -m venv venv
```

### 2. Ativar o ambiente virtual

* **Windows (PowerShell):**

  ```bash
  .\venv\Scripts\activate
  ```
* **Linux/macOS:**

  ```bash
  source venv/bin/activate
  ```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

Se não tiver o `requirements.txt` ainda, crie com o conteúdo:

```
PyQt5
sounddevice
numpy
pynput
pillow
```

---

### 4. Gerar os sprites de teste

```bash
python src/generate_assets.py
```

Isso criará a pasta `assets/` com placeholders em PNG (um bonequinho simples).

---

### 5. Rodar o overlay

```bash
python main.py
```

---

## 🎮 Controles

* **Microfone** → anima a boca (fechada, meia, aberta).
* **Piscar automático** → a cada \~3s.
* **Teclado:**

  * `1` → expressão feliz
  * `2` → expressão triste
  * `0` → expressão neutra

---

## 🔮 Próximos Passos

* Substituir os placeholders em `assets/` por seus próprios sprites (PNG transparentes).
* Adicionar mais expressões e animações (GIFs ou spritesheets).
* Integrar **tracking facial** com `mediapipe` para sincronizar olhos e cabeça.
