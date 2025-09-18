# Luxonis Webcam Bridge

A Python script that turns your Luxonis camera into a virtual webcam for video conferencing applications like Zoom, Teams, and Google Meet.

## Features

- Creates a virtual webcam device using v4l2loopback
- Configurable resolution and frame rate
- Optimized for video conferencing (720p @ 15fps by default for balanced quality/bandwidth)
- Easy setup with a single shell script

## Requirements

- Luxonis camera (OAK-D, OAK-1, etc.)
- Linux system with v4l2loopback support
- Python 3.6+
- Required Python packages: `depthai`, `pyvirtualcam`, `opencv-python`, `numpy`

## Installation

1. Install v4l2loopback kernel module:
   ```bash
   sudo apt install v4l2loopback-dkms
   ```

2. Install Python dependencies:
   ```bash
   pip3 install depthai pyvirtualcam opencv-python numpy
   ```

3. Make the run script executable:
   ```bash
   chmod +x run_luxonis_webcam.sh
   ```

## Usage

### Quick Start
Simply run the provided shell script:
```bash
./run_luxonis_webcam.sh
```

This will:
- Load the v4l2loopback kernel module
- Start the camera bridge at 720p @ 15fps
- Create a virtual camera device at `/dev/video0`

### Custom Settings
You can customize resolution and frame rate:
```bash
# Higher quality for presentations (more bandwidth)
./run_luxonis_webcam.sh --width 1920 --height 1080 --fps 30

# Lower bandwidth for poor connections
./run_luxonis_webcam.sh --width 640 --height 480 --fps 10

# Custom 1080p at 10fps
./run_luxonis_webcam.sh --width 1920 --height 1080 --fps 10
```

### Manual Setup
If you prefer to run commands manually:

```bash
# Load kernel module
sudo modprobe -r v4l2loopback 2>/dev/null || true
sudo modprobe v4l2loopback video_nr=0 card_label="Luxonis Camera" exclusive_caps=1

# Run the bridge
python3 luxonis_v4l2_bridge.py
```

## Configuration Options

| Parameter | Default | Description |
|-----------|---------|-------------|
| `--width` | 1280 | Video width in pixels |
| `--height` | 720 | Video height in pixels |
| `--fps` | 15 | Frame rate (frames per second) |

## Recommended Settings

| Use Case | Resolution | FPS | Bandwidth | Quality |
|----------|------------|-----|-----------|---------|
| **Default (balanced)** | 720p | 15 | Medium | Good |
| **Low bandwidth** | 480p | 10 | Low | Basic |
| **High quality** | 1080p | 30 | High | Excellent |
| **Presentations** | 1080p | 10 | Medium | Sharp text |

## Troubleshooting

### Camera not detected
- Ensure your Luxonis camera is connected via USB 3.0
- Check if the device appears: `lsusb | grep Luxonis`
- Try a different USB port or cable

### Permission denied
- Make sure you have permissions to access video devices
- Add your user to the `video` group: `sudo usermod -a -G video $USER`
- Log out and back in

### Virtual camera not appearing in apps
- Check if the device was created: `ls -la /dev/video*`
- Some applications may need to be restarted to detect new cameras
- Try refreshing the camera list in your video conferencing app

### Module loading issues
The script requires sudo access to load the v4l2loopback kernel module. If you get permission errors, run the modprobe commands manually with sudo.

## Technical Details

The bridge works by:
1. Capturing frames from the Luxonis camera using the DepthAI API
2. Converting the color format from RGB to BGR for compatibility
3. Streaming the frames to a virtual camera device via pyvirtualcam
4. The virtual camera appears as a standard webcam to applications

## License

This project is open source. Feel free to modify and distribute.