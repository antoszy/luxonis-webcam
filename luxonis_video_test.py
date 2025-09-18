#!/usr/bin/env python3

import cv2
import depthai as dai
import numpy as np

def create_pipeline():
    # Create pipeline
    pipeline = dai.Pipeline()
    
    # Define source and output
    camRgb = pipeline.create(dai.node.ColorCamera)
    xout = pipeline.create(dai.node.XLinkOut)
    
    xout.setStreamName("rgb")
    
    # Properties
    camRgb.setPreviewSize(1920, 1080)
    camRgb.setInterleaved(False)
    camRgb.setColorOrder(dai.ColorCameraProperties.ColorOrder.RGB)
    camRgb.setFps(30)
    
    # Linking
    camRgb.preview.link(xout.input)
    
    return pipeline

def main():
    # Create pipeline
    pipeline = create_pipeline()
    
    # Connect to device and start pipeline
    try:
        with dai.Device(pipeline) as device:
            print("Connected to Luxonis device successfully!")
            print(f"Device info: {device.getDeviceInfo()}")
            
            # Get the output queue
            q = device.getOutputQueue(name="rgb", maxSize=4, blocking=False)
            
            print("Press 'q' to quit, 's' to save a frame")
            
            while True:
                inRgb = q.get()
                
                # Get BGR frame for OpenCV
                cvFrame = inRgb.getCvFrame()
                
                # Display the frame
                cv2.imshow("Luxonis Camera - Video Conferencing Ready", cvFrame)
                
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break
                elif key == ord('s'):
                    cv2.imwrite("luxonis_frame.jpg", cvFrame)
                    print("Frame saved as luxonis_frame.jpg")
                    
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure your Luxonis camera is connected and you have the required dependencies installed.")
    
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()