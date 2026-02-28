import cv2 as cv
import numpy as np

def thresholding(img):
    imgHSV = cv.cvtColor(img,cv.COLOR_BGR2HSV)
    lowerWhite = np.array([0,0,200])
    upperWhite = np.array([179,255,255])
    maskWhite = cv.inRange(imgHSV,lowerWhite,upperWhite)
    return maskWhite

def warpImg(img,points,w,h):
    pts1 = np.float32(points)
    pts2 = np.float32([[0,0],[w,0],[0,h],[w,h]])
    matrix = cv.getPerspectiveTransform(pts1,pts2)
    imgWarp = cv.warpPerspective(img,matrix,(w,h))
    return imgWarp


def nothing(a):
    pass    

def initializeTrackbars(intialTracbarVals,wT=480, hT=240):
    cv.namedWindow("Trackbars")
    cv.resizeWindow("Trackbars", 360, 240)
    cv.createTrackbar("Width Top", "Trackbars", intialTracbarVals[0],wT//2, nothing)
    cv.createTrackbar("Height Top", "Trackbars", intialTracbarVals[1], hT, nothing)
    cv.createTrackbar("Width Bottom", "Trackbars", intialTracbarVals[2],wT//2, nothing)
    cv.createTrackbar("Height Bottom", "Trackbars", intialTracbarVals[3], hT, nothing)    

def valTrackbars(wT=480, hT=240):
    widthTop = cv.getTrackbarPos("Width Top", "Trackbars")
    heightTop = cv.getTrackbarPos("Height Top", "Trackbars")
    widthBottom = cv.getTrackbarPos("Width Bottom", "Trackbars")
    heightBottom = cv.getTrackbarPos("Height Bottom", "Trackbars")
    points = np.float32([(widthTop, heightTop), (wT-widthTop, heightTop),
                      (widthBottom , heightBottom ), (wT-widthBottom, heightBottom)])
    return points