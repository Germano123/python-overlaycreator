from PIL import Image, ImageDraw, ImageFont
import os

# pasta de saída
os.makedirs("assets", exist_ok=True)

# tamanho da tela do personagem
WIDTH, HEIGHT = 400, 600

def save_img(name, draw_func):
    img = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw_func(draw)
    img.save(f"assets/{name}.png")

# corpo base
def corpo(draw):
    draw.ellipse([100, 150, 300, 450], fill=(200, 180, 255, 255))  # corpo
    draw.ellipse([130, 40, 270, 200], fill=(255, 220, 200, 255))   # cabeça

# olhos abertos
def olho_aberto(draw):
    draw.ellipse([160, 100, 190, 140], fill=(0, 0, 0, 255))
    draw.ellipse([210, 100, 240, 140], fill=(0, 0, 0, 255))

# olhos fechados
def olho_fechado(draw):
    draw.line([160, 120, 190, 120], fill=(0, 0, 0, 255), width=4)
    draw.line([210, 120, 240, 120], fill=(0, 0, 0, 255), width=4)

# bocas
def boca_fechada(draw):
    draw.line([180, 170, 220, 170], fill=(150, 0, 0, 255), width=3)

def boca_meia(draw):
    draw.rectangle([180, 165, 220, 180], fill=(200, 50, 50, 255))

def boca_aberta(draw):
    draw.ellipse([180, 160, 220, 190], fill=(255, 0, 0, 255))

# expressões
def expressao_feliz(draw):
    draw.arc([150, 60, 250, 140], start=200, end=340, fill=(255, 0, 0, 255), width=4)

def expressao_triste(draw):
    draw.arc([150, 80, 250, 160], start=20, end=160, fill=(0, 0, 255, 255), width=4)

# salvar todos
save_img("corpo", corpo)
save_img("olho_aberto", olho_aberto)
save_img("olho_fechado", olho_fechado)
save_img("boca_fechada", boca_fechada)
save_img("boca_meia", boca_meia)
save_img("boca_aberta", boca_aberta)
save_img("expressao_feliz", expressao_feliz)
save_img("expressao_triste", expressao_triste)

print("✅ Placeholders gerados em /assets")
