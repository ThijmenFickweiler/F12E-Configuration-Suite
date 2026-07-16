import sys
import time

from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPixmap, QPainter, QFont, QColor, QGuiApplication, QAction
from PyQt6.QtWidgets import QApplication, QSplashScreen, QMainWindow, QLabel, QWidget, QTabWidget, QTreeWidget, \
    QTextEdit, QDockWidget

active_project = ""

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("F12E Motion Suite")
        self.resize(1200, 800)

        menu_bar = self.menuBar()
        file_menu = menu_bar.addMenu("File")

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)

        file_menu.addAction(exit_action)

        self.tabs = QTabWidget()
        self.tabs.addTab(QTextEdit("Tab1"), "Tab1")
        self.tabs.addTab(QTextEdit("Tab2"), "Tab2")
        self.setCentralWidget(self.tabs)

        self.left_tree = QTreeWidget()
        self.left_tree.setHeaderLabel("No Drive Connected")

        left_dock = QDockWidget("Project Tree", self)
        left_dock.setWidget(self.left_tree)
        self.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, left_dock)

        right_dock = QDockWidget("Properties", self)
        right_dock.setWidget(QTextEdit("Property inspector"))
        self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, right_dock)

        bottom_dock = QDockWidget("Compile", self)
        bottom_dock.setWidget(QTextEdit(">>> terminal output..."))
        self.addDockWidget(Qt.DockWidgetArea.BottomDockWidgetArea, bottom_dock)

        self.setDockNestingEnabled(True)


def load_stuff():
    return None
class startup_splash_screen(QWidget):
    def center(self):
        screen = QGuiApplication.primaryScreen().geometry()
        self.move(
            (screen.width() - self.width()) // 2,
            (screen.height() - self.height()) // 2
        )

    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        self.setFixedSize(600, 350)

        self.splash_screen_background = QLabel(self)
        self.splash_screen_background.setPixmap(QPixmap("splash.png"))
        self.splash_screen_background.setScaledContents(True)
        self.splash_screen_background.resize(self.size())
        self.splash_screen_background.lower()

        self.bottom_left_label = QLabel("Preparing experience", self)
        self.bottom_left_label.move(10, self.height() - 30)

        self.center()
def run_startup_step(splash, text, func):
    splash.bottom_left_label.setText(text)
    splash.bottom_left_label.adjustSize()
    QApplication.processEvents()

    result = func()
    time.sleep(0.25)
    return result

def main():
    app = QApplication(sys.argv)

    splash = startup_splash_screen()
    splash.show()

    run_startup_step(splash, "Loading Supported Products...", load_stuff)
    run_startup_step(splash, "Loading IDE Tree...", load_stuff)
    run_startup_step(splash, "Starting communication...", load_stuff)
    run_startup_step(splash, "Loading UI...", load_stuff)

    splash.close()

    main_window = MainWindow()
    main_window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()