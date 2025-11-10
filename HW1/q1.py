import cv2
import numpy as np
import os

from utils import  get_gray_and_corners, refine_and_collect_corners, findCalibrate


def findCorners(self):
    point_3d = []
    point_2d = []

    for file in self.files:
        image, gray, ret, corners = get_gray_and_corners(self.file_folder, file)
        if ret :
            new_corners = refine_and_collect_corners(gray, corners, point_3d, point_2d)
            image_output = cv2.drawChessboardCorners( image, (11, 8), new_corners, ret )
            
            cv2.namedWindow("Corners", cv2.WINDOW_NORMAL)
            cv2.resizeWindow("Corners", 1024, 1024)
            cv2.imshow("Corners", image_output)
            cv2.waitKey(1000)
    cv2.destroyAllWindows()


def findInstrinsic(self):
    result_matrix = findCalibrate(self)
    self.message_print(f"Intrinsic: \n{result_matrix[1]}")
 

def findExtrinsic(self, index):

    result_matrix = findCalibrate(self)
    rotation_mat = cv2.Rodrigues(result_matrix[3][index - 1])[0]
    extrinsic_mat = np.hstack([rotation_mat, result_matrix[4][index - 1]])
    self.message_print(f"Extrinsic: \n{extrinsic_mat}")


def findDistorsion(self):
    result_matrix = findCalibrate(self)
    self.message_print(f"Distorsion: \n{result_matrix[2]}")


def showResultClick(self):
    result_matrix = findCalibrate(self)

    for file in self.files:
        image = cv2.imread(os.path.join(self.file_folder, file))
        height, width = image.shape[:2]
        newcameramatrix, (x, y, w, h) = cv2.getOptimalNewCameraMatrix(result_matrix[1], result_matrix[2], (width, height), 0, (width, height))
        undistort = cv2.undistort(image, result_matrix[1], result_matrix[2], None, newcameramatrix)
        undistort = undistort[y : y + h, x : x + w]
        image = cv2.resize(image, (720, 720))
        undistort = cv2.resize(undistort, (720, 720))
        images = np.hstack([undistort, image])
        cv2.imshow("undistorted", images)
        cv2.waitKey(1000)

    cv2.destroyAllWindows()