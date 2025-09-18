#!/bin/bash

echo "Testing virtual camera with ffplay (if available)..."
if command -v ffplay &> /dev/null; then
    echo "Opening virtual camera in ffplay - close window to continue"
    ffplay -f v4l2 /dev/video10 -video_size 1920x1080 -framerate 30 &
    sleep 3
    echo "If you see video, the camera is working. Close the window to continue."
    wait
else
    echo "ffplay not available, trying with vlc..."
    if command -v vlc &> /dev/null; then
        vlc v4l2:///dev/video10 &
        echo "VLC should open - if you see video, the camera works"
        sleep 5
        pkill vlc
    else
        echo "Neither ffplay nor vlc available for testing"
    fi
fi

echo "Checking camera formats..."
v4l2-ctl --device=/dev/video10 --list-formats-ext