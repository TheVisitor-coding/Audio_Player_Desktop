import sys
import pyaudio
import wave
import subprocess
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtCore import QTimer
from interface_test import Ui_MainWindow
from PySide6.QtCore import QUrl
from datetime import datetime
from PySide6.QtGui import QPixmap

chunk = 1024
p = pyaudio.PyAudio()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
    
        self.player = QMediaPlayer(self)
        self.audio_out = QAudioOutput(self)
        self.player.setAudioOutput(self.audio_out)
        
        sourceFile = QUrl.fromLocalFile('./assets/audio.wav')
        self.player.setSource(sourceFile)
        self.audio_out.setVolume(50)
        self.ui.cover.setPixmap(QPixmap("./assets/outerwilds.jpg"))
        self.ui.cover.setScaledContents(True)
        self.ui.cover.setFixedSize(330, 330)
        
        self.player.durationChanged.connect(self.on_duration_changed)
        self.player.positionChanged.connect(self.on_position_changed)
        self.player.mediaStatusChanged.connect(self.on_status_changed)

        self.ip = None
        self.timer_value = 0

        # Connexion du clic du bouton
        self.ui.btnIp.clicked.connect(self.show_ip)
        self.ui.play.clicked.connect(self.player.play)
        self.ui.pause.clicked.connect(self.player.pause)
        self.ui.stop.clicked.connect(self._stop)
    
        
        self.timer.start(1000)
        self.update_time()
        
    def show_ip(self):
        commande = "ipconfig getifaddr en0"
        try:
            resultat = subprocess.run(
                commande, shell=True, text=True, capture_output=True, timeout=3
            )
            self.ip = (resultat.stdout or "").strip()
            if not self.ip:
                QMessageBox.warning(self, "Adresse IP", "Impossible de détecter l’IP (en0).")
                return
            self.ui.ipText.setPlainText(f"Votre IP est : {self.ip}")
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Échec de la commande : {e}")

    def update_time(self):
        time = datetime.now().strftime("%H:%M:%S")
        self.ui.time.setText(f"{time}")
        self.ui.time.adjustSize()
        
    
    # Timer controls
    def on_duration_changed(self, duration):
        self.duration_sec = duration / 1000
        self.ui.progressBar.setMaximum(int(self.duration_sec))
        
    def on_position_changed(self, position):
        self.timer_value = position / 1000
        self.ui.progressBar.setValue(int(self.timer_value))
    
    def on_status_changed(self, status):
        if status == QMediaPlayer.MediaStatus.EndOfMedia:
            self._stop()
            
    def _stop(self):
        self.player.stop()
        self.timer_value = 0
        self.ui.progressBar.setValue(0)
    

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())
