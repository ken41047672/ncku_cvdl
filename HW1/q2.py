import cv2
import numpy as np
import os
from utils import findCalibrate


def draw_point(image, point, length):
    image_point = np.int32(point).reshape(-1, 2)
    for i in range(length):
        image = cv2.line(image, tuple(image_point[2 * i]), tuple(image_point[2 * i + 1]), (0, 0, 255), 15)
    return image


def show_word_on_board_click(self, s, vertically=False):
    matrix = findCalibrate(self)
    s = s.upper()
    c = []
    if vertically:
        lib = os.path.join(self.file_folder, "Q2_db/alphabet_db_vertical.txt")
    else:
        lib = os.path.join(self.file_folder, "Q2_db/alphabet_db_onboard.txt")

    fs = cv2.FileStorage(lib, cv2.FILE_STORAGE_READ)

    string_length = 0
    for i in range(len(s)):
        if s[i].encode("UTF-8").isalpha() and not s[i].isdigit():
            c.append(fs.getNode(s[i]).mat())
            string_length += 1

    adjust = [[7, 5, 0], [4, 5, 0], [1, 5, 0], [7, 2, 0], [4, 2, 0], [1, 2, 0]]

    for i in range(string_length):
        for j in range(len(c[i])):
            c[i][j][0] = [x + y for x, y in zip(c[i][j][0], adjust[i])]
            c[i][j][1] = [x + y for x, y in zip(c[i][j][1], adjust[i])]

    for i in range(len(self.files)):
        image = cv2.imread(os.path.join(self.file_folder, self.files[i]))
        rv = cv2.Rodrigues(matrix[3][i])[0]
        tv = matrix[4][i]

        
        axis = []
        for j in range(len(c)):
            axis.append(np.array(c[j], dtype=np.float32).reshape(-1, 3))
            image_points, _ = cv2.projectPoints(axis[j], rv, tv, matrix[1], matrix[2])
            image = draw_point(image, image_points, len(c[j]))

        cv2.namedWindow("Augmented Reality", cv2.WINDOW_NORMAL)
        cv2.resizeWindow("Augmented Reality", 720, 720)
        cv2.imshow("Augmented Reality", image)
        cv2.waitKey(1000)
    cv2.destroyAllWindows()

