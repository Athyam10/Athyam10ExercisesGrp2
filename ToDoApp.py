import json

from PyQt6 import uic
from PyQt6.QtCore import QAbstractTableModel, Qt, QDate
from PyQt6.QtGui import QImage
from PyQt6.QtWidgets import QApplication, QMainWindow, QHeaderView

MainWindowUI, _ = uic.loadUiType("mainwindow.ui")

class TodoModel(QAbstractTableModel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.todos = self._load()
        self.headers = ["S.No", "Task", "Due Date"]

    def _load(self):
        try:
            with open("data.db", mode="r", encoding="utf-8") as todo_db:
                todos = json.load(todo_db)
                normalized = []
                for item in todos:
                    # item may be a list/tuple in one of several shapes:
                    #  - [text, date]
                    #  - [status, text, date]
                    #  - (text, date)
                    if not (isinstance(item, list) or isinstance(item, tuple)):
                        continue
                    if len(item) == 2:
                        # common current format: [text, date]
                        text = item[0]
                        date = item[1]
                    elif len(item) >= 3:
                        # could be [status, text, date] or other variants
                        if isinstance(item[0], bool) and isinstance(item[1], str):
                            # [status, text, date]
                            text = item[1]
                            date = item[2] if len(item) > 2 else ""
                        else:
                            # fallback: take first two elements as text/date
                            text = item[0]
                            date = item[1] if len(item) > 1 else ""
                    else:
                        # empty or unexpected shape
                        continue
                    normalized.append((text, date))
                return normalized
        except (FileNotFoundError, json.JSONDecodeError):
            # File missing or contains merge-conflict/invalid JSON — treat as empty list
            return []

    def data(self, index, role):
        if role == Qt.ItemDataRole.DisplayRole:
            text, date = self.todos[index.row()]
            column = index.column()
            if column == 0:  # Serial number column
                return str(index.row() + 1)
            elif column == 1:  # Task column
                return text
            elif column == 2:  # Due Date column
                return date

    def rowCount(self, index):
        return len(self.todos)

    def columnCount(self, index):
        return len(self.headers)

    def headerData(self, section, orientation, role):
        if role == Qt.ItemDataRole.DisplayRole and orientation == Qt.Orientation.Horizontal:
            return self.headers[section]
        return None

    def add(self, todo_text, due_date):
        self.todos.append((todo_text, due_date))
        self._save()

    def _save(self):
        with open("data.db", mode="w", encoding="utf-8") as todo_db:
            json.dump(self.todos, todo_db)
        self.layoutChanged.emit()

    def delete(self, index):
        try:
            del self.todos[index]
        except IndexError:
            return
        self._save()

    def complete(self, index):
        # kept for compatibility with MainWindow; this app uses S.No instead of status
        # no-op to avoid crashes when UI still calls complete
        try:
            _ = self.todos[index]
        except Exception:
            return

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = MainWindowUI()
        self.ui.setupUi(self)
        self.model = TodoModel()
        self.ui.todoView.setModel(self.model)
        # Set up the date edit
        self.ui.dueDateEdit.setDate(QDate.currentDate())
        self.ui.dueDateEdit.setDisplayFormat("yyyy-MM-dd")
        self.ui.dueDateEdit.setCalendarPopup(True)
        # Adjust column widths
        header = self.ui.todoView.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Fixed)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setMinimumSectionSize(50)
        header.resizeSection(0, 50)
        # Connect buttons to their respective methods
        self.ui.addButton.pressed.connect(self.add)
        self.ui.deleteButton.pressed.connect(self.delete)
        self.ui.completeButton.pressed.connect(self.complete)

    def add(self):
        if text := self.ui.todoEdit.text():
            due_date = self.ui.dueDateEdit.date().toString("yyyy-MM-dd")
            self.model.add(text, due_date)
            self.ui.todoEdit.clear()

    def delete(self):
        if indexes := self.ui.todoView.selectedIndexes():
            index = indexes[0]
            self.model.delete(index.row())
            self.ui.todoView.clearSelection()

    def complete(self):
        if indexes := self.ui.todoView.selectedIndexes():
            index = indexes[0]
            self.model.complete(index.row())
            self.ui.todoView.clearSelection()

app = QApplication([])
window = MainWindow()
window.show()
app.exec()