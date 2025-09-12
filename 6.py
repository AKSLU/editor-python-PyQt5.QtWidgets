import sys
import subprocess
from PyQt5.QtWidgets import QApplication, QMainWindow, QTextEdit, QFileDialog, QAction, QMessageBox



class SimpleEditor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Python Note")
        self.setGeometry(100, 100, 600, 400)

        self.text_area = QTextEdit()
        self.setCentralWidget(self.text_area)

        self.create_tools()

    def create_tools(self):
        tools = self.addToolBar("Tools")

        save_action = QAction("Save", self)
        save_action.triggered.connect(self.save_file)
        tools.addAction(save_action)

        open_action = QAction("Open", self)
        open_action.triggered.connect(self.open_file)
        tools.addAction(open_action)

        run_action = QAction("Run", self)
        run_action.triggered.connect(self.run_script)
        tools.addAction(run_action)

        cut_action = QAction("Cut", self)
        cut_action.triggered.connect(self.text_area.cut)
        tools.addAction(cut_action)

        select_all_action = QAction("Select All", self)
        select_all_action.triggered.connect(self.text_area.selectAll)
        tools.addAction(select_all_action)

    def save_file(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save file", "", "Python files (*.py);;All files (*)")
        if path:
            try:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(self.text_area.toPlainText())
            except Exception as e:
                QMessageBox.critical(self, "Error save", str(e))

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Open file", "", "All files (*)")
        if path:
            try:
                with open(path, "r", encoding="utf-8") as f:
                    self.text_area.setPlainText(f.read())
            except Exception as e:
                QMessageBox.critical(self, "Error open", str(e))

    def run_script(self):
        code = self.text_area.toPlainText()
        temp_filename = "temp_script.py"

        try:
            with open(temp_filename, "w", encoding="utf-8") as f:
                f.write(code)

            process = subprocess.Popen(
                [sys.executable, temp_filename], 
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            output, error = process.communicate()

            self.text_area.append("\n\n=== Result ===")
            if output:
                self.text_area.append(output)
            if error:
                self.text_area.append("[Error]:\n" + error)

        except Exception as e:
            QMessageBox.critical(self, "Error run", str(e))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SimpleEditor()
    window.show()
    sys.exit(app.exec_())


