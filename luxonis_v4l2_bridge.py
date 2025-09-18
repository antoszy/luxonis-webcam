#!/usr/bin/env python3

import cv2
import depthai as dai
import pyvirtualcam
import numpy as np
import argparse

def create_pipeline(width=1280, height=720, fps=15):
    # Create pipeline
    pipeline = dai.Pipeline()

    # Define source and output
    camRgb = pipeline.create(dai.node.ColorCamera)
    xout = pipeline.create(dai.node.XLinkOut)

    xout.setStreamName("rgb")

    # Properties for video conferencing
    camRgb.setPreviewSize(width, height)  # Configurable resolution
    camRgb.setInterleaved(False)
    camRgb.setColorOrder(dai.ColorCameraProperties.ColorOrder.RGB)
    camRgb.setFps(fps)

    # Linking
    camRgb.preview.link(xout.input)

    return pipeline

def main():
    parser = argparse.ArgumentParser(description='Luxonis Camera Virtual Webcam Bridge')
    parser.add_argument('--fps', type=int, default=15, help='Frame rate (default: 15)')
    parser.add_argument('--width', type=int, default=1280, help='Width (default: 1280)')
    parser.add_argument('--height', type=int, default=720, help='Height (default: 720)')
    args = parser.parse_args()
    
    # Create pipeline
    pipeline = create_pipeline(args.width, args.height, args.fps)
    
    try:
        # Connect to device and start pipeline
        with dai.Device(pipeline) as device:
            print("Connected to Luxonis device successfully!")
            print(f"Creating virtual camera at {args.width}x{args.height}@{args.fps}fps")
            
            # Get the output queue
            q = device.getOutputQueue(name="rgb", maxSize=4, blocking=False)
            
            # Create virtual camera with specific format for better compatibility
            with pyvirtualcam.Camera(width=args.width, height=args.height, fps=args.fps, fmt=pyvirtualcam.PixelFormat.BGR) as cam:
                print(f"Virtual camera created: {cam.device}")
                print("Your Luxonis camera is now available as a virtual webcam!")
                print("You can use it in video conferencing apps like Zoom, Teams, etc.")
                print("Press Ctrl+C to stop")
                
                while True:
                    inRgb = q.get()
                    
                    # Get frame and convert to proper format
                    frame = inRgb.getCvFrame()
                    
                    # Frame is already in BGR format, send directly
                    cam.send(frame)
                    cam.sleep_until_next_frame()
                    
    except KeyboardInterrupt:
        print("\nStopping virtual camera...")
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure you have installed: pip3 install pyvirtualcam")
        print("And that your Luxonis camera is connected.")

if __name__ == "__main__":
    main()