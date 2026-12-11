from PySide6.QtWidgets import QMainWindow, QTableWidgetItem, QMessageBox
from ui_tabs import Ui_MainWindow
import db


class CatalogForm(QMainWindow):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.current_id = None
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("СпортТовары - " + user["login"] + " - роль " + user["role"])

        self.ui.tableMain.setColumnCount(6)
        self.ui.tableMain.setHorizontalHeaderLabels(
            ["ID", "Наименование", "Категория", "Бренд", "Материал", "Цена"]
        )
        self.ui.refreshBtn.clicked.connect(self.load_products)
        self.ui.addBtn.clicked.connect(self.show_selected)

        if user["role"] == "admin":
            self.ui.adminTable.setColumnCount(5)
            self.ui.adminTable.setHorizontalHeaderLabels(
                ["ID", "Наименование", "Бренд", "Материал", "Цена"]
            )
            self.ui.adminTable.itemSelectionChanged.connect(self.admin_selected)
            self.ui.addProductBtn.clicked.connect(self.product_add)
            self.ui.saveBtn.clicked.connect(self.product_save)
            self.ui.delBtn.clicked.connect(self.product_delete)
            self.load_admin()
        else:
            self.ui.tabs.setTabVisible(1, False)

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

    def load_admin(self):
        rows = db.query("SELECT * FROM product ORDER BY name")
        self.ui.adminTable.setRowCount(len(rows))
        for i, p in enumerate(rows):
            values = [
                str(p["id"]), p["name"], p["brand"], p["material"] or "", "%.2f" % p["price"],
            ]
            for j, v in enumerate(values):
                self.ui.adminTable.setItem(i, j, QTableWidgetItem(v))

    def admin_selected(self):
        row = self.ui.adminTable.currentRow()
        if row < 0:
            return
        self.current_id = int(self.ui.adminTable.item(row, 0).text())
        self.ui.nameEdit.setText(self.ui.adminTable.item(row, 1).text())
        self.ui.brandEdit.setText(self.ui.adminTable.item(row, 2).text())
        self.ui.materialEdit.setText(self.ui.adminTable.item(row, 3).text())
        self.ui.priceEdit.setText(self.ui.adminTable.item(row, 4).text())

    def product_add(self):
        if not self.ui.nameEdit.text().strip():
            QMessageBox.warning(self, "Ошибка", "Введите наименование")
            return
        db.execute(
            "INSERT INTO product (name, category, brand, material, price) "
            "VALUES (%s, %s, %s, %s, %s)",
            (
                self.ui.nameEdit.text(), "Разное", self.ui.brandEdit.text(),
                self.ui.materialEdit.text(), self.ui.priceEdit.text() or 0,
            ),
        )
        self.load_admin()
        self.load_products()

    def product_save(self):
        if not self.current_id:
            QMessageBox.warning(self, "Ошибка", "Выбери товар в таблице")
            return
        db.execute(
            "UPDATE product SET name=%s, brand=%s, material=%s, price=%s WHERE id=%s",
            (
                self.ui.nameEdit.text(), self.ui.brandEdit.text(),
                self.ui.materialEdit.text(), self.ui.priceEdit.text() or 0,
                self.current_id,
            ),
        )
        self.load_admin()
        self.load_products()

    def product_delete(self):
        if not self.current_id:
            return
        answer = QMessageBox.question(self, "Удаление", "Удалить товар")
        if answer != QMessageBox.Yes:
            return
        db.execute("DELETE FROM product WHERE id=%s", (self.current_id,))
        self.current_id = None
        self.load_admin()
        self.load_products()