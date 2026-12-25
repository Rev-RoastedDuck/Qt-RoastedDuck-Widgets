"""
Qt-RoastedDuck-Widgets
======================
Qt widgets-based implementation of the Material Design specification.

Repository at https://github.com/Rev-RoastedDuck/Qt-RoastedDuck-Widgets.

Demo are available at https://github.com/Rev-RoastedDuck/Qt-RoastedDuck-Widgets/tree/main/Demo.

Examples are available at https://github.com/Rev-RoastedDuck/Qt-RoastedDuck-Widgets/tree/main/examples.

Information:
    WeChat: Roast_71.
    csdnBlog: https://blog.csdn.net/m0_72760466?type=blog.

:copyright: (c) 2023 by Rev-RoastedDuck.
:license: GPLv3, see LICENSE for more details.
"""
from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPen, QColor, QBrush, QPainterPath, QPaintEvent
from PySide6.QtCore import Qt, QPoint, QRect, QSize


class RouletteWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.__paramsConfig()
        self.setFixedSize(QSize(self.radius * 2 + 10, self.radius * 2 + 10))

    def __paramsConfig(self):
        self.current_angle = 0  # 当前摇杆角度

        # 颜色
        self.color_brush_bottom = QColor(97, 57, 143, 100)
        self.color_pen_triangle_bottom = QColor(97, 57, 143, 255)
        self.color_pen_handle_idle = QColor(97, 57, 143, 255)
        self.color_pen_handle_active = QColor(255, 92, 122, 255)
        self.color_brush_handle = QColor(97, 57, 143, 120)

        # 尺寸
        self.radius = 45
        self.side_length_triangle = 10
        self.radius_handle = 12

    def setParams(self,
                  radius: int = 45,
                  side_length_triangle: int = 10,
                  radius_handle: int = 12,
                  color_brush_bottom: QColor = QColor(97, 57, 143, 100),
                  color_pen_triangle_bottom: QColor = QColor(97, 57, 143, 255),
                  color_pen_handle_idle: QColor = QColor(97, 57, 143, 255),
                  color_pen_handle_active: QColor = QColor(255, 0, 0, 255),
                  color_brush_handle: QColor = QColor(97, 57, 143, 120),
                  ) -> None:
        """
        :param radius:                      组件半径大小
        :param side_length_triangle:        方位图标三角形的边长
        :param radius_handle:               摇杆手柄的半径
        :param color_brush_bottom:          圆形底盘的颜色
        :param color_pen_triangle_bottom:   方位图标的颜色
        :param color_pen_handle_idle:       摇杆静止时手柄的颜色
        :param color_pen_handle_active:     摇杆转动时手柄的颜色
        :param color_brush_handle:          摇杆手柄的填充颜色
        :return:
        """
        self.radius = radius
        self.side_length_triangle = side_length_triangle
        self.radius_handle = radius_handle

        self.color_brush_bottom = color_brush_bottom
        self.color_pen_triangle_bottom = color_pen_triangle_bottom
        self.color_pen_handle_idle = color_pen_handle_idle
        self.color_pen_handle_active = color_pen_handle_active
        self.color_brush_handle = color_brush_handle

        self.setFixedSize(QSize(self.radius * 2 + 10, self.radius * 2 + 10))
        self.update()

    def paintEvent(self, event: QPaintEvent) -> None:
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHints(QPainter.SmoothPixmapTransform | QPainter.Antialiasing)
        painter.translate(self.width() // 2, self.height() // 2)

        self.__drawBottom(painter)
        self.__drawTriangleBottom(painter)
        self.__drawHandle(painter)

    def __drawBottom(self, painter: QPainter) -> None:
        """圆形底盘"""
        painter.save()
        painter.setPen(Qt.NoPen)
        painter.setBrush(QBrush(self.color_brush_bottom))
        painter.drawEllipse(QPoint(0, 0), self.radius, self.radius)
        painter.restore()

    def __drawTriangleBottom(self, painter: QPainter) -> None:
        """方位图标"""
        side_length_big_triangle = self.side_length_triangle
        side_length_little_triangle = side_length_big_triangle // 2 - 2
        r = self.radius - 5

        # 大三角形路径
        path = QPainterPath()
        path.moveTo(0, 0)
        path.lineTo(side_length_big_triangle, -side_length_big_triangle)
        path.moveTo(0, 0)
        path.lineTo(side_length_big_triangle, side_length_big_triangle)

        # 小三角形路径
        point = [QPoint(side_length_big_triangle - side_length_little_triangle, 0),
                 QPoint(side_length_big_triangle, side_length_little_triangle),
                 QPoint(side_length_big_triangle, -side_length_little_triangle)]

        painter.save()
        pen = QPen(self.color_pen_triangle_bottom)
        pen.setCapStyle(Qt.RoundCap)
        pen.setWidth(3)
        painter.setPen(pen)

        # 左
        painter.save()
        painter.translate(-r, 0)
        painter.drawPath(path)
        painter.drawConvexPolygon(point)
        painter.restore()
        # 上
        painter.save()
        painter.translate(0, -r)
        painter.rotate(90)
        painter.drawPath(path)
        painter.drawConvexPolygon(point)
        painter.restore()
        # 右
        painter.save()
        painter.translate(r, 0)
        painter.rotate(180)
        painter.drawPath(path)
        painter.drawConvexPolygon(point)
        painter.restore()
        # 下
        painter.save()
        painter.translate(0, r)
        painter.rotate(270)
        painter.drawPath(path)
        painter.drawConvexPolygon(point)
        painter.restore()

        painter.restore()

    def __drawHandle(self, painter: QPainter) -> None:
        """摇杆"""
        y_triangle = -self.radius + 10  # 指示器(小三角形)的y坐标
        center_distance = self.radius - self.radius_handle - 10  # 小圆圆心位置
        triangle_point = [QPoint(10, 0), QPoint(0, -9), QPoint(-10, 0),
                          QPoint(-7, 0), QPoint(0, -4), QPoint(7, 0)]

        painter.save()
        painter.setPen(Qt.NoPen)
        painter.setBrush(QBrush(self.color_brush_handle))

        if self.current_angle == 0:
            # 静止状态
            painter.save()
            pen = QPen(self.color_pen_handle_idle)
            pen.setWidth(3)
            painter.setPen(pen)
            painter.drawEllipse(QPoint(0, 0), self.radius_handle, self.radius_handle)
            painter.restore()
        else:
            # 转动状态
            painter.save()
            painter.rotate(self.current_angle)

            # 绘制三角形
            painter.save()
            painter.setBrush(QBrush(self.color_pen_handle_active))
            painter.translate(QPoint(0, y_triangle))
            painter.drawConvexPolygon(triangle_point)
            painter.restore()

            # 绘制圆弧
            painter.save()
            pen = QPen(self.color_pen_handle_active)
            pen.setWidth(3)
            pen.setCapStyle(Qt.RoundCap)
            painter.setPen(pen)
            painter.drawArc(QRect(-self.radius, -self.radius, self.radius * 2, self.radius * 2), 70 * 16, 40 * 16)
            painter.restore()

            # 绘制圆形
            painter.save()
            pen = QPen(self.color_pen_handle_idle)
            pen.setWidth(1)
            painter.setPen(pen)
            painter.drawEllipse(QPoint(0, -center_distance), self.radius_handle, self.radius_handle)
            painter.restore()

            painter.restore()

        painter.restore()

    def updateValue(self, value: float) -> None:
        """
        更新摇杆的角度
        :param value: 0~360的角度, 0表示静止
        :return:
        """
        self.current_angle = value
        self.update()
