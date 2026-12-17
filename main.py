#!/usr/bin/python3

import cv2
import numpy as np

from count import countDices
from files import files

if __name__ == "__main__":
    print(cv2.__version__)
    print(np.__version__)


    images = files()
    for path in images:
        img = cv2.imread(path, cv2.IMREAD_COLOR)

        if img is None:
            continue

        img = cv2.resize(img, (800,600))
        
        count = countDices(img)
        print(count)
    
