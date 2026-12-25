"""
RouletteWidgetBox Test Instructions
===================================
How to run:
    Execute from the python directory: python examples/instrument/roulette_box.py
    Or run this file directly (requires rrd_widgets to be importable).

Key bindings (the RouletteWidgetBox inside the window must have focus):
    Left joystick:
        W: up    A: left    S: down    D: right    Space: back to center
        Q: rotate clockwise (fine)    E: rotate counter-clockwise (fine)
    Right joystick:
        J: up    B: left    N: down    M: right
        H: rotate clockwise (fine)    K: rotate counter-clockwise (fine)
    The joystick springs back to the center after the key is released.
"""
import math

from PySide6.QtWidgets import QApplication, QWidget, QHBoxLayout, QVBoxLayout
from PySide6.QtGui import QKeyEvent
from PySide6.QtCore import Qt

from rrd_widgets import RouletteWidget

class RouletteWidgetBox(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.uiInit()

    def uiInit(self):
        self.resize(240, 140)
        self.setStyleSheet("background-color:rgba(255, 255, 255,255);")
        self.setFocusPolicy(Qt.StrongFocus)

        self.roulette_l = RouletteWidget(self)
        self.roulette_r = RouletteWidget(self)

        self.current_rotate_l = 0
        self.current_rotate_r = 0

        self.key_rotate_l_dict = {
            Qt.Key_W: 360,
            Qt.Key_A: 270,
            Qt.Key_S: 180,
            Qt.Key_D: 90,
            Qt.Key_Space: 0
        }
        self.key_rotate_r_dict = {
            Qt.Key_J: 360,
            Qt.Key_N: 180,
            Qt.Key_B: 270,
            Qt.Key_M: 90,
        }

        self.roulette_layout = QHBoxLayout(self)
        self.roulette_layout.setSpacing(40)
        self.roulette_layout.setContentsMargins(0, 10, 0, 0)
        self.roulette_layout.setAlignment(Qt.AlignTop | Qt.AlignHCenter)
        self.roulette_layout.addWidget(self.roulette_l)
        self.roulette_layout.addWidget(self.roulette_r)

    def keyPressEvent(self, event: QKeyEvent) -> None:
        super().keyPressEvent(event)
        key = event.key()

        if key in self.key_rotate_l_dict:
            self.current_rotate_l = self.key_rotate_l_dict[key]
            self.roulette_l.updateValue(self.current_rotate_l)
        elif key in self.key_rotate_r_dict:
            self.current_rotate_r = self.key_rotate_r_dict[key]
            self.roulette_r.updateValue(self.current_rotate_r)
        elif key == Qt.Key_Q:
            self.current_rotate_l += 3
            self.roulette_l.updateValue(self.current_rotate_l)
        elif key == Qt.Key_E:
            self.current_rotate_l -= 3
            self.roulette_l.updateValue(self.current_rotate_l)
        elif key == Qt.Key_H:
            self.current_rotate_r += 3
            self.roulette_r.updateValue(self.current_rotate_r)
        elif key == Qt.Key_K:
            self.current_rotate_r -= 3
            self.roulette_r.updateValue(self.current_rotate_r)

    def keyReleaseEvent(self, event: QKeyEvent) -> None:
        super().keyReleaseEvent(event)
        key = event.key()
        if key in self.key_rotate_l_dict or key in (Qt.Key_Q, Qt.Key_E):
            self.roulette_l.updateValue(0)
        elif key in self.key_rotate_r_dict or key in (Qt.Key_H, Qt.Key_K):
            self.roulette_r.updateValue(0)

    def __toAngle(self, x: float, y: float) -> float:
        """
        Convert the joystick's 2D offset to an angle.
        :param x: x-axis offset of the joystick
        :param y: y-axis offset of the joystick
        :return: angle in 0~360 degrees, 0 at origin
        """
        if x == 0 and y == 0:
            return 0
        angle_rad = math.atan2(x, y)
        if angle_rad < 0:
            angle_rad += 2 * math.pi
        return math.degrees(angle_rad)

    def updateValue(self, l_x: float, l_y: float, r_x: float, r_y: float) -> None:
        """
        Update the display according to the offsets of the left/right joysticks.
        :param l_x: x-axis offset of the left joystick
        :param l_y: y-axis offset of the left joystick
        :param r_x: x-axis offset of the right joystick
        :param r_y: y-axis offset of the right joystick
        :return:
        """
        self.roulette_l.updateValue(self.__toAngle(l_x, l_y))
        self.roulette_r.updateValue(self.__toAngle(r_x, r_y))

class Window1(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.uiInit()

    def uiInit(self):
        self.resize(450, 240)
        self.setStyleSheet("background-color:rgb(255,255,255);")

        self.roulette_box = RouletteWidgetBox(self)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 40)
        main_layout.addWidget(self.roulette_box, 0, Qt.AlignCenter)

        self.roulette_box.setFocus()


if __name__ == '__main__':
    app = QApplication()
    w = Window1()
    w.setWindowTitle("rrd-widget")
    w.show()
    app.exec()
