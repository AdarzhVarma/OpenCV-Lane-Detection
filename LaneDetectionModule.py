import cv2
import numpy as np
import utils

def getLaneCurve(img):

    #### Step 1
    imgThres = utils.thresholding(img)

    #### Step 2
    h, w, c = img.shape
    points=utlis.valTrackbars()
    imgWrap = utils.wrapImg(img,points,w,h)

    cv2.imshow('Threshold',imgThres)
     cv2.imshow('wrap',imgWrap)
    return None


if __name__ == '__main__':
    cap = cv2.VideoCapture('Vid.mp4')
    initialTrackBarVals = {100,100,100,100}
    utils.initializeTrackbars(initialTrackBarVals)

    #utils

    while True:
        success, img = cap.read()
        img = cv2.resize(img,(480,240))
        getLaneCurve(img)
        cv2.imshow('Vid',img)
        cv2.waitKey(1)
        

