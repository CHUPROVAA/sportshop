import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui_login import Ui_MainWindow
from catalog_run import CatalogForm
import db


class LoginForm(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.loginBtn_ok = True
        self.ui.loginBtn.clicked.connect(self.check)
        self.catalog_form = None

    def check(self):
        rows = db.query(
            "SELECT id, login, role FROM users WHERE login=%s AND password=%s",
            (self.ui.loginEdit.text(), self.ui.passEdit.text()),
        )
        if not rows:
            QMessageBox.warning(self, "Ошибка", "Неверный логин или пароль")
            return
        self.catalog_form = CatalogForm(rows[0])
        self.catalog_form.show()
        self.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    form = LoginForm()
    form.show()
    sys.exit(app.exec())