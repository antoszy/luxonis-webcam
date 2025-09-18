#!/usr/bin/env python3

import cv2
import depthai as dai
import pyvirtualcam
import numpy as np
import argparse

def create_pipeline():
    # Create pipeline
    pipeline = dai.Pipeline()
    
    # Define sources and outputs
    monoLeft = pipeline.create(dai.node.MonoCamera)
    monoRight = pipeline.create(dai.node.MonoCamera)
    depth = pipeline.create(dai.node.StereoDepth)
    depthOut = pipeline.create(dai.node.XLinkOut)
    
    depthOut.setStreamName("depth")
    
    # MonoCamera properties
    monoLeft.setResolution(dai.MonoCameraProperties.SensorResolution.THE_720_P)
    monoLeft.setBoardSocket(dai.CameraBoardSocket.LEFT)
    monoRight.setResolution(dai.MonoCameraProperties.SensorResolution.THE_720_P)
    monoRight.setBoardSocket(dai.CameraBoardSocket.RIGHT)
    
    # Create depth output with smoother settings
    depth.setDefaultProfilePreset(dai.node.StereoDepth.PresetMode.HIGH_ACCURACY)
    depth.initialConfig.setMedianFilter(dai.MedianFilter.KERNEL_7x7)
    depth.setLeftRightCheck(True)
    depth.setSubpixel(True)  # Enable subpixel for smoother depth
    depth.initialConfig.setConfidenceThreshold(200)  # Higher confidence threshold
    depth.initialConfig.setBilateralFilterSigma(64)  # Enable bilateral filtering for smoothness
    
    # Linking
    monoLeft.out.link(depth.left)
    monoRight.out.link(depth.right)
    depth.depth.link(depthOut.input)
    
    return pipeline

def colorize_depth(depth_frame, min_depth=0, max_depth=10000):
    """Convert depth frame to colorized visualization"""
    # Normalize depth to 0-255 range
    depth_normalized = np.interp(depth_frame, (min_depth, max_depth), (0, 255)).astype(np.uint8)
    
    # Apply colormap
    depth_colorized = cv2.applyColorMap(depth_normalized, cv2.COLORMAP_JET)
    
    # Set invalid depth to black
    depth_colorized[depth_frame == 0] = [0, 0, 0]
    
    return depth_colorized

def main():
    parser = argparse.ArgumentParser(description='Luxonis Depth Camera Virtual Webcam Bridge')
    parser.add_argument('--fps', type=int, default=30, help='Frame rate (default: 30)')
    parser.add_argument('--width', type=int, default=1280, help='Width (default: 1280)')
    parser.add_argument('--height', type=int, default=720, help='Height (default: 720)')
    parser.add_argument('--min-depth', type=int, default=200, help='Min depth in mm (default: 200)')
    parser.add_argument('--max-depth', type=int, default=2000, help='Max depth in mm (default: 2000)')
    parser.add_argument('--colormap', choices=['jet', 'hot', 'cool', 'rainbow', 'plasma'], 
                        default='jet', help='Colormap for depth visualization (default: jet)')
    args = parser.parse_args()
    
    # Colormap mapping
    colormaps = {
        'jet': cv2.COLORMAP_JET,
        'hot': cv2.COLORMAP_HOT,
        'cool': cv2.COLORMAP_COOL,
        'rainbow': cv2.COLORMAP_RAINBOW,
        'plasma': cv2.COLORMAP_PLASMA
    }
    
    # Create pipeline
    pipeline = create_pipeline()
    
    try:
        # Connect to device and start pipeline
        with dai.Device(pipeline) as device:
            print("Connected to Luxonis device successfully!")
            print(f"Creating depth virtual camera at {args.width}x{args.height}@{args.fps}fps")
            print(f"Depth range: {args.min_depth}-{args.max_depth}mm with {args.colormap} colormap")
            
            # Get the output queue
            q = device.getOutputQueue(name="depth", maxSize=4, blocking=False)
            
            # Create virtual camera
            with pyvirtualcam.Camera(width=args.width, height=args.height, fps=args.fps) as cam:
                print(f"Virtual depth camera created: {cam.device}")
                print("Your Luxonis depth camera is now available as a virtual webcam!")
                print("Depth visualization: Red=close, Blue=far")
                print("Press Ctrl+C to stop")
                
                while True:
                    inDepth = q.get()
                    
                    # Get depth frame
                    depth_frame = inDepth.getFrame()
                    
                    # Apply Gaussian blur for additional smoothing
                    depth_frame = cv2.GaussianBlur(depth_frame, (5, 5), 0)
                    
                    # Colorize depth
                    depth_normalized = np.interp(depth_frame, (args.min_depth, args.max_depth), (0, 255)).astype(np.uint8)
                    depth_colorized = cv2.applyColorMap(depth_normalized, colormaps[args.colormap])
                    
                    # Set invalid depth to black
                    depth_colorized[depth_frame == 0] = [0, 0, 0]
                    
                    # Convert BGR to RGB for virtual camera
                    frame_rgb = cv2.cvtColor(depth_colorized, cv2.COLOR_BGR2RGB)
                    
                    # Send frame to virtual camera
                    cam.send(frame_rgb)
                    cam.sleep_until_next_frame()
                    
    except KeyboardInterrupt:
        print("\nStopping depth virtual camera...")
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure you have a stereo depth camera (OAK-D series) connected.")
        print("Mono cameras (OAK-1) don't support depth sensing.")

if __name__ == "__main__":
    main()