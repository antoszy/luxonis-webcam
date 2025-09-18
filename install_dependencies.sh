#!/bin/bash

# Installation script for Luxonis webcam dependencies

set -e

echo "Updating package lists..."
sudo apt update

echo "Installing system dependencies..."
sudo apt install -y python3-pip v4l-utils usbutils python3-opencv v4l2loopback-dkms v4l2loopback-utils

echo "Installing Python packages..."
pip3 install depthai depthai-sdk opencv-python pyvirtualcam

echo "Setting up v4l2loopback to auto-load on boot..."
echo 'v4l2loopback' | sudo tee -a /etc/modules

echo "Installation complete!"
echo "Run './run_luxonis_webcam.sh' to start using your Luxonis camera as webcam"