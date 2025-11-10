import cv2
import numpy as np
import os
obj_point = np.array([
[ 0, 0, 0.],
[ 1, 0, 0.],
[ 2, 0, 0.],
[ 3, 0, 0.],
[ 4, 0, 0.],
[ 5, 0, 0.],
[ 6, 0, 0.],
[ 7, 0, 0.],
[ 8, 0, 0.],
[ 9, 0, 0.],
[10, 0, 0.],
[ 0, 1, 0.],
[ 1, 1, 0.],
[ 2, 1, 0.],
[ 3, 1, 0.],
[ 4, 1, 0.],
[ 5, 1, 0.],
[ 6, 1, 0.],
[ 7, 1, 0.],
[ 8, 1, 0.],
[ 9, 1, 0.],
[10, 1, 0.],
[ 0, 2, 0.],
[ 1, 2, 0.],
[ 2, 2, 0.],
[ 3, 2, 0.],
[ 4, 2, 0.],
[ 5, 2, 0.],
[ 6, 2, 0.],
[ 7, 2, 0.],
[ 8, 2, 0.],
[ 9, 2, 0.],
[10, 2, 0.],
[ 0, 3, 0.],
[ 1, 3, 0.],
[ 2, 3, 0.],
[ 3, 3, 0.],
[ 4, 3, 0.],
[ 5, 3, 0.],
[ 6, 3, 0.],
[ 7, 3, 0.],
[ 8, 3, 0.],
[ 9, 3, 0.],
[10, 3, 0.],
[ 0, 4, 0.],
[ 1, 4, 0.],
[ 2, 4, 0.],
[ 3, 4, 0.],
[ 4, 4, 0.],
[ 5, 4, 0.],
[ 6, 4, 0.],
[ 7, 4, 0.],
[ 8, 4, 0.],
[ 9, 4, 0.],
[10, 4, 0.],
[ 0, 5, 0.],
[ 1, 5, 0.],
[ 2, 5, 0.],
[ 3, 5, 0.],
[ 4, 5, 0.],
[ 5, 5, 0.],
[ 6, 5, 0.],
[ 7, 5, 0.],
[ 8, 5, 0.],
[ 9, 5, 0.],
[10, 5, 0.],
[ 0, 6, 0.],
[ 1, 6, 0.],
[ 2, 6, 0.],
[ 3, 6, 0.],
[ 4, 6, 0.],
[ 5, 6, 0.],
[ 6, 6, 0.],
[ 7, 6, 0.],
[ 8, 6, 0.],
[ 9, 6, 0.],
[10, 6, 0.],
[ 0, 7, 0.],
[ 1, 7, 0.],
[ 2, 7, 0.],
[ 3, 7, 0.],
[ 4, 7, 0.],
[ 5, 7, 0.],
[ 6, 7, 0.],
[ 7, 7, 0.],
[ 8, 7, 0.],
[ 9, 7, 0.],
[10, 7, 0.]
])
obj_point = obj_point.astype(np.float32)
criterias = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)

def get_gray_and_corners(file_folder, file):
    # read image and find chessboard corners

    img = cv2.imread(os.path.join(file_folder, file))
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    ret, corners = cv2.findChessboardCorners(gray, (11, 8), None)

    return img, gray, ret, corners

def refine_and_collect_corners(gray, corners, point_3d, point_2d):

    #refine corner locations to subpixel accuracy, collect points
  
    new_corners = cv2.cornerSubPix(gray, corners, (15, 15), (-1, -1), criterias)
    point_3d.append(obj_point.copy())
    point_2d.append(new_corners.astype(np.float32))

    point_3d = [p.astype(np.float32) for p in point_3d]
    point_2d = [p.astype(np.float32) for p in point_2d]
    
    return new_corners

def findCalibrate(self):
    point_3d = []
    point_2d = []
    for file in self.files:

        _, gray, ret, corners = get_gray_and_corners(self.file_folder, file)

        if ret :
            _ = refine_and_collect_corners(gray, corners, point_3d, point_2d)
    
    result_matrix = cv2.calibrateCamera(point_3d, point_2d, gray.shape[::-1], None, None)
    return result_matrix    
