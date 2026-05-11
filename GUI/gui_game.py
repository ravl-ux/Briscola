from PySide6.QtWidgets import QApplication, QWidget, QMainWindow
from PySide6.QtCore import QSize

class CardGameWindow(QMainWindow):
    def __init__(self,f):
        super().__init__()

        self.flags = f
        
        
        
    
    def init_gui(self):
       
        self.setWindowTitle('Briscola')
        self.setFixedSize(500,500)

        if self.flags.fullscreen:
            self.showMaximized()
        else:
            self.show()

def getparser():
    import argparse
    parser = argparse.ArgumentParser(formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    parser.add_argument('-f','--fullscreen', action='store_true')
    args = parser.parse_args()
    return args

def main():
    import sys
    app = QApplication(sys.argv)
    f = getparser()
    mw = CardGameWindow(f)
    mw.init_gui()
    app.exec()

if __name__ == '__main__':
    main()

