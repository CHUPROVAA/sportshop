import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem, QMessageBox
from ui_main import Ui_MainWindow
import db


class MainForm(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.tableMain.setColumnCount(6)
        self.ui.tableMain.setHorizontalHeaderLabels(
            ["ID", "Наименование", "Категория", "Бренд", "Материал", "Цена"]
        )
        self.ui.refreshBtn.clicked.connect(self.load_products)
        self.ui.addBtn.clicked.connect(self.show_selected)
        self.load_products()

    def load_products(self):
        rows = db.query("SELECT * FROM product ORDER BY name")
        self.ui.tableMain.setRowCount(len(rows))
        for i, p in enumerate(rows):
            values = [
                str(p["id"]), p["name"], p["category"], p["brand"],
                p["material"] or "", "%.2f" % p["price"],
            ]
            for j, v in enumerate(values):
                self.ui.tableMain.setItem(i, j, QTableWidgetItem(v))

    def show_selected(self):
        row = self.ui.tableMain.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Внимание", "Выбери строку")
            return
        name = self.ui.tableMain.item(row, 1).text()
        QMessageBox.information(self, "Выбрано", name)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    form = MainForm()
    form.show()
    sys.exit(app.exec())