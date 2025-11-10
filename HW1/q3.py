import cv2


def disparityMap(self):
    if self.leftImage and self.rightImage:
        
        imageLeft = cv2.imread(self.leftImage)
        imageRight = cv2.imread(self.rightImage)
        grayLeft = cv2.cvtColor(imageLeft, cv2.COLOR_BGR2GRAY)
        grayRight = cv2.cvtColor(imageRight, cv2.COLOR_BGR2GRAY)

        stereo = cv2.StereoBM_create(numDisparities = 432, blockSize = 25)
        disparity = stereo.compute(grayLeft, grayRight)
        disparity = cv2.normalize(disparity, None, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX, dtype=cv2.CV_8U)
        disparity_show = cv2.cvtColor(disparity, cv2.COLOR_GRAY2RGB)
        
        cv2.namedWindow("disparity", cv2.WINDOW_NORMAL)
        cv2.resizeWindow("disparity", 704, 479)
        cv2.imshow("disparity", disparity_show)
    
        cv2.namedWindow("image Left", cv2.WINDOW_NORMAL)
        cv2.resizeWindow("image Left", 704, 479)
        cv2.imshow("image Left", imageLeft)

        cv2.namedWindow("image Right", cv2.WINDOW_NORMAL)
        cv2.resizeWindow("image Right",704, 479)
        cv2.imshow("image Right", imageRight)
        
        cv2.waitKey()
    cv2.destroyAllWindows()