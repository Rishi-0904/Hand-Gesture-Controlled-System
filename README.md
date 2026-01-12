# Hand Gesture Controlled System

A real-time hand gesture recognition system that allows you to control your computer using hand gestures. Built with OpenCV, MediaPipe, and machine learning algorithms.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-green.svg)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10+-orange.svg)

## 🌟 Features

### Gesture Recognition
- **10+ Hand Gestures**: Fist, Palm, Peace, Thumbs Up/Down, Pointing, Pinch, OK, Rock, Call Me
- **Real-time Detection**: Uses MediaPipe for fast and accurate hand tracking
- **Multi-finger Tracking**: Tracks all 21 hand landmarks

### Control Modes

#### 🖱️ Mouse Mode
- Move cursor with index finger
- Click with pinch gesture
- Smooth cursor movement with configurable sensitivity

#### 🔊 Volume Mode
- Control system volume by adjusting thumb-index distance
- Visual feedback with percentage display
- Smooth volume transitions

#### 💡 Brightness Mode
- Adjust screen brightness with thumb-index distance
- Real-time brightness control
- Visual percentage indicator

#### 🎵 Media Mode
- Play/Pause with Rock gesture
- Next track with Peace gesture
- Previous track support

### Additional Features
- **FPS Display**: Monitor performance in real-time
- **Multiple Control Modes**: Switch between modes with keyboard shortcuts
- **Gesture Cooldown**: Prevents accidental repeated actions
- **Mirror Effect**: Flipped camera view for natural interaction

## 📋 Requirements

- Python 3.8 or higher
- Webcam
- Windows OS (for volume and brightness control)

## 🚀 Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/Hand-Gesture-Controlled-System.git
cd Hand-Gesture-Controlled-System
```

2. **Create a virtual environment** (recommended)
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## 💻 Usage

### Running the Application

```bash
python main.py
```

### Keyboard Controls

| Key | Action |
|-----|--------|
| `m` | Switch to Mouse mode |
| `v` | Switch to Volume mode |
| `b` | Switch to Brightness mode |
| `n` | Disable control |
| `q` | Quit application |

### Supported Gestures

| Gesture | Description | Action |
|---------|-------------|--------|
| 👊 Fist | All fingers closed | Click (in mouse mode) |
| ✋ Palm | All fingers open | Stop/Reset |
| ✌️ Peace | Index + Middle fingers up | Screenshot / Next track |
| 👍 Thumbs Up | Only thumb up | Volume up |
| 👎 Thumbs Down | Thumb down | Volume down |
| 👉 Pointing | Only index finger up | Mouse control |
| 👌 OK Sign | Thumb + Index circle | Switch to brightness mode |
| 🤘 Rock | Index + Pinky up | Play/Pause media |
| 🤙 Call Me | Thumb + Pinky up | Reserved |

## 🏗️ Project Structure

```
Hand-Gesture-Controlled-System/
├── main.py                  # Main application entry point
├── hand_tracker.py          # Hand detection and tracking module
├── gesture_recognizer.py   # Gesture recognition logic
├── system_controller.py    # System control (volume, brightness, mouse)
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## 🔧 Configuration

Edit `config.py` to customize:

- Camera settings (resolution, FPS)
- Detection confidence thresholds
- Gesture sensitivity
- Control mode defaults
- Keyboard shortcuts
- UI colors and display options

## 🎯 How It Works

1. **Hand Detection**: MediaPipe detects hands and extracts 21 landmarks
2. **Finger Tracking**: Analyzes finger positions to determine which fingers are up
3. **Gesture Recognition**: Matches finger patterns to predefined gestures
4. **Action Execution**: Executes corresponding system actions based on current mode
5. **Visual Feedback**: Displays real-time information on screen

## 🛠️ Modules

### HandDetector (`hand_tracker.py`)
- Hand detection using MediaPipe
- Landmark extraction
- Finger state detection
- Distance calculation between landmarks

### GestureRecognizer (`gesture_recognizer.py`)
- Pattern matching for gestures
- Pinch detection
- Swipe detection
- Gesture naming and mapping

### SystemController (`system_controller.py`)
- Mouse control with PyAutoGUI
- Volume control with PyCaw
- Brightness control with screen-brightness-control
- Keyboard shortcuts

## 🐛 Troubleshooting

### Camera not detected
- Check if camera is connected and not in use by another application
- Try changing `CAMERA_INDEX` in `config.py`

### Volume/Brightness control not working
- Ensure you're running on Windows
- Check if required system permissions are granted
- Some laptops may not support brightness control via software

### Poor gesture detection
- Ensure good lighting conditions
- Keep hand within camera frame
- Adjust `DETECTION_CONFIDENCE` in `config.py`

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- [MediaPipe](https://mediapipe.dev/) for hand tracking
- [OpenCV](https://opencv.org/) for computer vision
- [PyAutoGUI](https://pyautogui.readthedocs.io/) for system control

## 📧 Contact

For questions or suggestions, please open an issue on GitHub.

---

**Note**: This system requires a webcam and works best in well-lit environments. Some features may be platform-specific (Windows recommended for full functionality).
