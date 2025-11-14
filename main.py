import random,sys,string
from functools import partial
from PySide6.QtWidgets import QApplication,QMainWindow,QMessageBox,QFileDialog
from PySide6.QtNetwork import QNetworkAccessManager,QNetworkRequest
from PySide6.QtCore import QUrl
from ui_mainwindow import Ui_MainWindow

class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.manager = QNetworkAccessManager()
        self.ui.pushButton_path.clicked.connect(partial(self.get_path))
        self.ui.pushButton_start.clicked.connect(partial(self.start))
    
    def get_path(self):
        path = QFileDialog.getExistingDirectory(self,"Choose your path","")
        if path:
            self.ui.lineEdit_path.setText(path)

    def start(self):
        url = self.ui.lineEdit_url.text()
        path = self.ui.lineEdit_path.text()
        if not url or not path:
            self.ui.label_result.setText("Please Enter url or choose path ....")
            return
        file_name = url.split("/")[-1]
        self.full_path = path + "/" + file_name
        request = QNetworkRequest(QUrl(url))
        self.reply = self.manager.get(request)
        self.reply.downloadProgress.connect(self.progress)
        self.reply.finished.connect(self.finished)
    
    def progress(self,bytes_received,bytes_total):
        if bytes_total > 0:
            percent = int((bytes_received / bytes_total) * 100)
            self.ui.label_result.setText(f"Downloading .... {percent}%")
    
    def finished(self):
        data = self.reply.readAll()
        with open(self.full_path,"wb") as f:
            f.write(data)
        self.ui.label_result.setText("Successfully Downloaded ✅")
        self.reply.deleteLater()


app = QApplication(sys.argv)
main = Main()
main.show()
app.exec()
