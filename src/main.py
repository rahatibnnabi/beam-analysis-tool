import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QIcon
from gui.main_window import BeamAnalysisApp
import os

__version__ = "1.0.0"

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Set the application icon - this affects taskbar and window icon
    icon_path = os.path.join(os.path.dirname(__file__), "resources", "icon", "beam.ico")
    app.setWindowIcon(QIcon(icon_path))
    
    window = BeamAnalysisApp()
    window.show()
    sys.exit(app.exec())