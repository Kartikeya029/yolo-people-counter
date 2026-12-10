
# YOLO People Counter 🚶

A real-time people detection and entrance counting system built using **YOLO11, ByteTrack, and OpenCV**.

The project detects people through a webcam, tracks their movement, and counts entries and exits using a virtual line.

## Features

- Real-time person detection using YOLO11n.
- Object tracking using ByteTrack.
- Virtual line crossing detection.
- Separate entry and exit counters.
- Live webcam visualization.
- Bounding box visualization.

## Technologies Used

- Python
- OpenCV
- Ultralytics YOLO11
- ByteTrack

## How It Works

1. The webcam captures video frames.
2. YOLO11 detects people in each frame.
3. ByteTrack assigns tracking IDs to detected objects.
4. The centre of each person's bounding box is calculated.
5. A virtual vertical line divides the frame into two sides.
6. The previous and current positions of each tracked person are compared.
7. Crossing from left to right increases the entry count.
8. Crossing from right to left increases the exit count.

## Installation

Clone the repository:

```bash
git clone https://github.com/Kartikeya029/yolo-people-counter.git
```

Navigate to the project directory:

```bash
cd yolo-people-counter
```

Install the required libraries:

```bash
pip install ultralytics opencv-python
```

## Run the Project

```bash
python yolo-people-counter.py
```

Allow webcam access when prompted.

Press `q` to exit the application.

## Limitations

- Tracking IDs may change when a person disappears or is temporarily lost.
- Rapid movement near the virtual line may cause occasional double-counting.
- The current implementation uses a fixed virtual line position.
- The system is not a facial recognition or person re-identification system.

## Future Improvements

- Improve counting accuracy and reduce duplicate counts.
- Add configurable virtual line positioning.
- Support multiple cameras.
- Save entry and exit statistics to a file.
- Explore more robust person re-identification methods.

## Author

**Kartikeya Shrotriya**

GitHub: [@Kartikeya029](https://github.com/Kartikeya029)
