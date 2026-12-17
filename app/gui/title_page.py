"""
TitlePage: the start screen, the app's name over a picture that fills the page.
"""

from pathlib import Path

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QFont, QLinearGradient, QPainter, QPainterPath, QPen, QPixmap
from PySide6.QtWidgets import QSizePolicy, QWidget

PICTURE = Path(__file__).parent / "assets" / "title.jpg"
TITLE = "Quantum Controller"
FONTS = ["Bahnschrift", "Segoe UI"]  # the first one installed is used
GLOW = QColor(60, 130, 255)
BACKGROUND = QColor(2, 6, 32)  # the picture's own dark blue
FOCUS_Y = 0.6         # which part stays when the height is cropped: 0 = top, 1 = bottom
TITLE_WIDTH = 0.68    # of the page width...
TITLE_HEIGHT = 0.1    # ...but no taller than this part of the page height
TITLE_CENTER_Y = 0.9  # below the atom


class TitlePage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.setAccessibleName(TITLE)
        self._picture = QPixmap(str(PICTURE))

    def paintEvent(self, _event):
        painter = QPainter(self)
        painter.setRenderHints(QPainter.RenderHint.Antialiasing
                               | QPainter.RenderHint.SmoothPixmapTransform)
        painter.fillRect(self.rect(), BACKGROUND)
        if not self._picture.isNull():
            painter.drawPixmap(QRectF(self.rect()), self._picture, self._visible_part())
        self._draw_shade(painter)
        self._draw_title(painter)

    def _visible_part(self):
        """The part of the picture that fills the page without stretching."""
        pw, ph = self._picture.width(), self._picture.height()
        scale = max(self.width() / pw, self.height() / ph)
        w, h = self.width() / scale, self.height() / scale
        return QRectF((pw - w) / 2, (ph - h) * FOCUS_Y, w, h)

    def _draw_shade(self, painter):
        """Darken the bottom, so the title stands out."""
        shade = QLinearGradient(0, self.height() * 0.65, 0, self.height())
        for position, alpha in ((0, 0), (0.5, 150), (1, 225)):
            color = QColor(BACKGROUND)
            color.setAlpha(alpha)
            shade.setColorAt(position, color)
        painter.fillRect(self.rect(), shade)

    def _draw_title(self, painter):
        """Bold capitals, white to light blue, with a blue glow like the atom's."""
        font = QFont(FONTS)
        font.setWeight(QFont.Weight.Bold)
        font.setLetterSpacing(QFont.SpacingType.PercentageSpacing, 112)
        font.setPixelSize(100)
        path = QPainterPath()
        path.setFillRule(Qt.FillRule.WindingFill)  # letters are made of overlapping strokes
        path.addText(0, 0, font, TITLE.upper())
        box = path.boundingRect()
        if box.isEmpty():
            return
        scale = min(self.width() * TITLE_WIDTH / box.width(),
                    self.height() * TITLE_HEIGHT / box.height())

        painter.save()
        painter.translate(self.width() / 2, self.height() * TITLE_CENTER_Y)
        painter.scale(scale, scale)
        painter.translate(-box.center())
        for width, alpha in ((26, 18), (18, 28), (11, 45), (5, 80)):  # wide and faint first
            color = QColor(GLOW)
            color.setAlpha(alpha)
            painter.strokePath(path, QPen(color, width, Qt.PenStyle.SolidLine,
                                          Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        fill = QLinearGradient(box.topLeft(), box.bottomLeft())
        fill.setColorAt(0.3, QColor("white"))
        fill.setColorAt(1, QColor(150, 205, 255))
        painter.fillPath(path, fill)
        painter.restore()
