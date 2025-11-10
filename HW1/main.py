import sys
import os
import re
import cv2
import numpy as np
from PyQt5.QtWidgets import QApplication, QMainWindow, QFileDialog, QMessageBox
from PyQt5.uic import loadUi
import q1, q2, q3, q4

class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super(MainWindow, self).__init__(parent)
        loadUi("./mainUi.ui", self)
        self.file_folder = ""
        self.files = []
        self.leftImage = ""
        self.rightImage = ""
        self.loadQ4_filename1 = ""
        self.loadQ4_filename2 = ""


        #Load file
        self.btn_LoadFolder.clicked.connect(self.load_files)
        self.btn_LoadImage_L.clicked.connect(self.load_image_L)
        self.btn_LoadImage_R.clicked.connect(self.load_image_R)

        #calibration
        self.btn_FindCorners.clicked.connect(self.find_corners)
        self.btn_FindIntrinsic.clicked.connect(self.find_intrinsic)
        self.btn_FindExtrinsic.clicked.connect(self.find_extrinsic)
        self.btn_FindDistortion.clicked.connect(self.find_distortion)
        self.btn_ShowResult.clicked.connect(self.show_result)
        
        #AugmentedReality
        self.btn_ShowWordsOnBoard.clicked.connect(self.show_word_on_board)
        self.btn_ShowWordsVertically.clicked.connect(self.show_words_vertically)

        #StereoDisparityMap
        self.btn_StereoDisparityMap.clicked.connect(self.show_stereo_disparity_map)

        #SIFT
        self.btn_SIFT_LoadImage1.clicked.connect(self.load_sift_image1)
        self.btn_SIFT_LoadImage2.clicked.connect(self.load_sift_image2)
        self.btn_SIFT_Keypoints.clicked.connect(self.show_sift_keypoints)
        self.btn_SIFT_MatchedKeypoints.clicked.connect(self.show_sift_matched_keypoints)
        
    def load_files(self):
        self.file_folder = str(QFileDialog.getExistingDirectory(self, "Select Directory"))
        self.files = sorted([i for i in os.listdir(self.file_folder) if re.search(".bmp", i)], key=lambda x: int(x.split(".")[0]))

    def load_image_L(self):
        self.leftImage = str(QFileDialog.getOpenFileName(self, "open file", ".")[0])

    def load_image_R(self):
        self.rightImage = str(QFileDialog.getOpenFileName(self, "open file", ".")[0])

    def find_corners(self):
        q1.findCorners(self.file_folder, self.files)

    def find_intrinsic(self):
        q1.findInstrinsic(self)

    def find_extrinsic(self):
        q1.findExtrinsic(self, int(str(self.spinBox_extrinsic_num.value())))
        pass

    def find_distortion(self):
        q1.findDistorsion(self)

    def show_result(self):
        q1.showResultClick(self)

    def show_word_on_board(self):
        q2.show_word_on_board_click(self, self.lineEdit.text(), vertically=False)

    def show_words_vertically(self):
        q2.show_word_on_board_click(self, self.lineEdit.text(), vertically=True)

    def show_stereo_disparity_map(self):
        q3.disparityMap(self)

    def load_sift_image1(self):
        self.loadQ4_filename1 = str( QFileDialog.getOpenFileName(self, "Choose a file")[0])

    def load_sift_image2(self):
        self.loadQ4_filename2 = str( QFileDialog.getOpenFileName(self, "Choose a file")[0])
    
    def show_sift_keypoints(self):
        q4.createKeyPoint(self)

    def show_sift_matched_keypoints(self):
        q4.matchedKeyPoint(self)

    def message_print(self, message):
        QMessageBox.information(None, "Result", message)

if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec_())