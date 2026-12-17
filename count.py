import cv2
from cv2.typing import MatLike
import numpy as np

def countDices(img: MatLike) -> int:
    count = 0

    img_gs = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    img_gs = cv2.medianBlur(img_gs, 9)

    _, img_gs = cv2.threshold(img_gs, 127, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    edges = cv2.Canny(img_gs, 50, 150)

    c_tree, h_tree = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    img_tree = img.copy()

    COLORS = [(255,0,0),(0,255,0),(0,0,255),(255,255,0),(255,0,255)]

    for i, cnt in enumerate(c_tree):
        depth = 0
        parent = h_tree[0][i][3]
        # Sprawdzamy głębokość kształtu w drzewie
        while parent != -1:
            depth += 1
            parent = h_tree[0][parent][3]


        color = COLORS[depth%3]
        cv2.drawContours(img_tree, [cnt], -1, color,3)

    cv2.imshow("test", img_tree)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return count
