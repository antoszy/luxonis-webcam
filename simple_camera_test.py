#!/usr/bin/env python3

import cv2

def test_camera(device_path):
    print(f"Testing camera at {device_path}")
    
    cap = cv2.VideoCapture(device_path)
    
    if not cap.isOpened():
        print(f"Cannot open camera at {device_path}")
        return False
    
    print(f"Camera opened successfully!")
    
    # Get camera properties
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    
    print(f"Resolution: {width}x{height}")
    print(f"FPS: {fps}")
    
    # Try to read a frame
    ret, frame = cap.read()
    if ret:
        print("Successfully read frame from camera!")
        print(f"Frame shape: {frame.shape}")
        return True
    else:
        print("Failed to read frame from camera")
        return False
    
    cap.release()

if __name__ == "__main__":
    # Test the virtual camera
    if test_camera("/dev/video10"):
        print("Virtual camera is working!")
    else:
        print("Virtual camera is not working")
        
    # Also test any other cameras
    for i in range(5):
        try:
            if test_camera(f"/dev/video{i}"):
                print(f"Camera /dev/video{i} is working")
        except:
            pass