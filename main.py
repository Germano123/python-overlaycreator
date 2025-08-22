import sys
import sounddevice as sd
import numpy as np
from PyQt5.QtWidgets import QApplication, QLabel, QWidget
from PyQt5.QtGui import QPixmap, QPainter
from PyQt5.QtCore import Qt, QTimer
from pynput import keyboard

class VtuberOverlay(QWidget):
    def __init__(self):
        super().__init__()

        # janela transparente
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setGeometry(100, 100, 400, 600)

        # carregar sprites
        self.corpo = QPixmap("assets/corpo.png")
        self.olho_aberto = QPixmap("assets/olho_aberto.png")
        self.olho_fechado = QPixmap("assets/olho_fechado.png")

        self.bocas = [
            QPixmap("assets/boca_fechada.png"),
            QPixmap("assets/boca_meia.png"),
            QPixmap("assets/boca_aberta.png")
        ]

        self.expressoes = {
            "default": None,
            "feliz": QPixmap("assets/expressao_feliz.png"),
            "triste": QPixmap("assets/expressao_triste.png")
        }
        self.expressao_atual = "default"

        # estados iniciais
        self.volume = 0
        self.olhos_abertos = True
        self.frame_boca = 0

        # timers
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(100)

        # piscar olhos
        self.timer_olhos = QTimer()
        self.timer_olhos.timeout.connect(self.piscar)
        self.timer_olhos.start(3000)

        # captura de áudio (mantém referência para não ser coletado)
        try:
            self.audio_stream = sd.InputStream(callback=self.audio_callback)
            self.audio_stream.start()
        except Exception as e:
            print("⚠️ Microfone não encontrado:", e)
            self.audio_stream = None

    def piscar(self):
        self.olhos_abertos = False
        QTimer.singleShot(150, lambda: setattr(self, "olhos_abertos", True))

    def audio_callback(self, indata, frames, time, status):
        vol = np.linalg.norm(indata) * 10
        self.volume = vol

    def update_frame(self):
        # muda boca conforme volume
        if self.volume < 5:
            self.frame_boca = 0
        elif self.volume < 20:
            self.frame_boca = 1
        else:
            self.frame_boca = 2

        self.update()  # repinta tela

    def paintEvent(self, event):
        painter = QPainter(self)

        # desenhar corpo
        painter.drawPixmap(0, 0, self.corpo)

        # desenhar olhos
        if self.olhos_abertos:
            painter.drawPixmap(0, 0, self.olho_aberto)
        else:
            painter.drawPixmap(0, 0, self.olho_fechado)

        # desenhar boca
        painter.drawPixmap(0, 0, self.bocas[self.frame_boca])

        # desenhar expressão (se não for default)
        if self.expressoes[self.expressao_atual]:
            painter.drawPixmap(0, 0, self.expressoes[self.expressao_atual])


def on_press(key):
    try:
        k = key.char
    except AttributeError:
        k = str(key)

    # troca expressões com teclas
    if k == "1":
        overlay.expressao_atual = "feliz"
    elif k == "2":
        overlay.expressao_atual = "triste"
    elif k == "0":
        overlay.expressao_atual = "default"


app = QApplication(sys.argv)
overlay = VtuberOverlay()
overlay.show()

listener = keyboard.Listener(on_press=)
listener.start()

sys.exit(app.exec_())
