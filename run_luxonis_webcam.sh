#!/bin/bash

# Script to run Luxonis camera as webcam
# Handles sudo commands needed for v4l2loopback

set -e

echo "Loading v4l2loopback kernel module..."
sudo modprobe -r v4l2loopback 2>/dev/null || true
sudo modprobe v4l2loopback video_nr=0 card_label="Luxonis Camera" exclusive_caps=1

echo "Starting Luxonis webcam bridge..."
python3 luxonis_v4l2_bridge.py "$@"