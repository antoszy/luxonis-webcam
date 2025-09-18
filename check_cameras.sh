#!/bin/bash

echo "Available video devices:"
ls -la /dev/video* 2>/dev/null || echo "No video devices found"

echo -e "\nDetailed camera information:"
v4l2-ctl --list-devices 2>/dev/null || echo "v4l2-ctl not available"

echo -e "\nTesting virtual camera (if running):"
if [ -e "/dev/video0" ]; then
    v4l2-ctl --device=/dev/video0 --list-formats-ext 2>/dev/null || echo "Cannot query /dev/video0"
fi