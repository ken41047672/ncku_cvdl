import cv2
import numpy as np


def createKeyPoint(self):
    if self.loadQ4_filename1 == "":
        return
    
    image = cv2.imread(self.loadQ4_filename1)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    sift = cv2.SIFT_create()
    keypoints, descriptors = sift.detectAndCompute(gray, None)

    keypointImage = cv2.drawKeypoints(gray, keypoints, None, color=(0, 255, 0))
    cv2.namedWindow("Keypoints", cv2.WINDOW_NORMAL)

    cv2.imshow("Keypoints", keypointImage)
    cv2.waitKey()
    cv2.destroyAllWindows()


def matchedKeyPoint(self):
    if self.loadQ4_filename1 == "" or self.loadQ4_filename2 == "":
        return

    image1 = cv2.imread(self.loadQ4_filename1)
    image2 = cv2.imread(self.loadQ4_filename2)
    gray1 = cv2.cvtColor(image1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(image2, cv2.COLOR_BGR2GRAY)

    sift = cv2.SIFT_create()
    keypoints1, descriptors1 = sift.detectAndCompute(gray1, None)
    keypoints2, descriptors2 = sift.detectAndCompute(gray2, None)

    matches = cv2.BFMatcher().knnMatch(descriptors1, descriptors2, k = 2)
    matches = sorted(matches, key=lambda x: x[0].distance / x[1].distance)
  

    goodMatches = []
    for m, n in matches:
        if m.distance < 0.75 * n.distance:
            goodMatches.append(m)

    output = cv2.drawMatches(gray1, keypoints1, gray2, keypoints2, goodMatches, None, flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)
    cv2.namedWindow("Matched", cv2.WINDOW_NORMAL)
    cv2.imshow("Matched", output)
    cv2.waitKey()
    cv2.destroyAllWindows()