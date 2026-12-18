import cv2
from cv2.typing import MatLike
import numpy as np

def countDices(img: MatLike) -> int:
    count = 0

    img_gs = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    blured = cv2.GaussianBlur(img_gs, (13,13), 0)
    _, thresh = cv2.threshold(blured, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    edges = cv2.Canny(thresh, 50, 150)

    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    img_die = img.copy()

    
    for contour in contours:

        # For testing
        area = cv2.contourArea(contour)

        if area < 1:
            continue


        # Find rect of the contour
        x, y, w, h = cv2.boundingRect(contour)

        # carve ROI
        roi = blured[y : y + h, x : x + w]
        
        # Create mask
        mask = np.zeros(roi.shape, dtype=np.uint8)
        cv2.drawContours(mask, [contour - [x, y]], -1, 255, -1)
        mask = cv2.erode(mask, np.ones((9,9),np.uint8))

        # Threshold the ROI
        _, circle_thresh = cv2.threshold(roi, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

        # Apply mask
        circle_thresh = cv2.bitwise_and(circle_thresh, mask)
        
        # Get inner circle contours
        circle_contours, _ = cv2.findContours(circle_thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        # Iterate over 
        for circle in circle_contours:
            c_area = cv2.contourArea(circle)
            c_peri = cv2.arcLength(circle, True)

            # If perimeter is zero it is a noise
            if c_peri == 0:
                continue

            # Find roundess factor (From some kind of formula idk)
            roundness = 4 * np.pi * c_area / (c_peri * c_peri)

            # Some black magic
            if 0.005 * area < c_area < 0.15 * area and roundness > 0.6:
                count+= 1
                cv2.drawContours(img_die, [circle + [x, y]], -1, (0, 255, 255), 2)
        

    cv2.imshow("test", img_die)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return count
