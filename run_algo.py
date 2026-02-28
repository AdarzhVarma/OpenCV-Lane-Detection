import cv2
import numpy as np
import utils

def getLaneCurveHeadless(img):
    #### Step 1: Thresholding
    imgThres = utils.thresholding(img)

    #### Step 2: Warping
    h, w, c = img.shape
    
    # Hardcoded values instead of trackbars, to run headless
    wT, hT = 480, 240
    widthTop = 150
    heightTop = 130
    widthBottom = 50
    heightBottom = 240
    
    points = np.float32([
        (widthTop, heightTop), 
        (wT-widthTop, heightTop),
        (widthBottom, heightBottom), 
        (wT-widthBottom, heightBottom)
    ])
    
    imgWarp = utils.warpImg(imgThres, points, w, h)
    
    # Convert single channel masks to BGR for stacking
    imgThresBGR = cv2.cvtColor(imgThres, cv2.COLOR_GRAY2BGR)
    imgWarpBGR = cv2.cvtColor(imgWarp, cv2.COLOR_GRAY2BGR)
    
    # Stack original, thresholded, and warped together
    stacked = np.hstack((img, imgThresBGR, imgWarpBGR))
    return stacked

if __name__ == '__main__':
    cap = cv2.VideoCapture('vid.mp4')
    
    frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    
    # We resize to 480x240 in the loop, so stacked width = 480*3, height = 240
    out = cv2.VideoWriter('output_lane_detection.mp4', cv2.VideoWriter_fourcc(*'mp4v'), fps, (480*3, 240))
    
    frame_count = 0
    while True:
        success, img = cap.read()
        if not success:
            break
            
        img = cv2.resize(img, (480, 240))
        stacked_frame = getLaneCurveHeadless(img)
        
        out.write(stacked_frame)
        frame_count += 1
        
        if frame_count > 300: # process first 300 frames to save time
            break
            
    cap.release()
    out.release()
    print("Video processing complete. Output saved to output_lane_detection.mp4")

