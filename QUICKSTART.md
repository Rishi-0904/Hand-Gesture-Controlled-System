# Quick Start Guide

## Installation

1. **Install Python 3.8+** (if not already installed)

2. **Run setup script**:
   ```bash
   python setup.py
   ```

3. **Or manually install**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

```bash
python main.py
```

## Quick Controls

### Keyboard Shortcuts
- **M** - Mouse Mode
- **V** - Volume Mode  
- **B** - Brightness Mode
- **N** - Disable Control
- **Q** - Quit

### Gestures at a Glance

```
👊 Fist          → Click
✋ Palm          → Stop/Reset
✌️ Peace         → Screenshot
👍 Thumbs Up     → Volume Up
👎 Thumbs Down   → Volume Down
👉 Pointing      → Mouse Control
👌 OK Sign       → Brightness Mode
🤘 Rock          → Play/Pause
```

## Modes Explained

### 🖱️ Mouse Mode (Default)
- **Point** with index finger to move cursor
- **Pinch** (thumb + index) to click

### 🔊 Volume Mode
- Adjust **distance** between thumb and index finger
- Closer = Lower volume
- Further = Higher volume

### 💡 Brightness Mode
- Same as volume mode
- Adjust **distance** between thumb and index finger

## Troubleshooting

### Camera Issues
```bash
# Check camera index in config.py
CAMERA_INDEX = 0  # Try 1, 2, etc.
```

### Performance Issues
```bash
# Reduce resolution in config.py
FRAME_WIDTH = 320
FRAME_HEIGHT = 240
```

### Detection Issues
```bash
# Increase confidence in config.py
DETECTION_CONFIDENCE = 0.5  # Lower = more sensitive
```

## Tips for Best Results

1. ✅ **Good lighting** - Face a light source
2. ✅ **Plain background** - Avoid cluttered backgrounds
3. ✅ **Keep hand visible** - Stay within camera frame
4. ✅ **Clear gestures** - Make distinct finger positions
5. ✅ **Steady movements** - Avoid jerky motions

## System Requirements

- **OS**: Windows (recommended), Linux, macOS
- **Python**: 3.8 or higher
- **Camera**: Any USB or built-in webcam
- **RAM**: 4GB minimum
- **Processor**: Dual-core or better

## File Structure

```
├── main.py                 # Run this file
├── hand_tracker.py         # Hand detection
├── gesture_recognizer.py   # Gesture logic
├── system_controller.py    # System control
├── config.py              # Settings
├── setup.py               # Installation helper
└── requirements.txt       # Dependencies
```

## Common Issues

**Q: Volume control not working?**  
A: Ensure you're on Windows. Some features are Windows-only.

**Q: Low FPS?**  
A: Reduce camera resolution in `config.py`

**Q: Gestures not detected?**  
A: Check lighting and lower `DETECTION_CONFIDENCE`

**Q: Mouse too sensitive?**  
A: Increase `MOUSE_SMOOTHING` in `config.py`

## Next Steps

- Customize gestures in `config.py`
- Add new gestures in `gesture_recognizer.py`
- Modify control actions in `main.py`

For detailed documentation, see **README.md**
