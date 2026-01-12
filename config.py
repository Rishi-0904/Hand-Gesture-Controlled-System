"""
Configuration settings for Hand Gesture Control System
"""

# Camera settings
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
FPS = 30

# Hand detection settings
MAX_HANDS = 1
DETECTION_CONFIDENCE = 0.7
TRACKING_CONFIDENCE = 0.7

# Gesture recognition settings
PINCH_THRESHOLD = 40
SWIPE_THRESHOLD = 50
GESTURE_COOLDOWN = 0.5  # seconds

# Volume control settings
VOLUME_MIN_DISTANCE = 30
VOLUME_MAX_DISTANCE = 200

# Brightness control settings
BRIGHTNESS_MIN_DISTANCE = 30
BRIGHTNESS_MAX_DISTANCE = 200

# Mouse control settings
MOUSE_SMOOTHING = 5
CLICK_HOLD_TIME = 1.0  # seconds
SCROLL_SENSITIVITY = 2

# Display settings
SHOW_FPS = True
SHOW_LANDMARKS = True
SHOW_GESTURE_NAME = True
FONT_SCALE = 1
FONT_THICKNESS = 2

# Control modes
class ControlMode:
    MOUSE = "mouse"
    VOLUME = "volume"
    BRIGHTNESS = "brightness"
    MEDIA = "media"
    NONE = "none"

# Default mode
DEFAULT_MODE = ControlMode.MOUSE

# Gesture to action mapping
GESTURE_ACTIONS = {
    'fist': 'click',
    'palm': 'stop',
    'peace': 'screenshot',
    'thumbs_up': 'volume_up',
    'thumbs_down': 'volume_down',
    'pointing': 'mouse_mode',
    'ok': 'brightness_mode',
    'rock': 'media_play_pause',
    'call_me': 'none'
}

# Keyboard shortcuts
SHORTCUTS = {
    'screenshot': ['win', 'shift', 's'],
    'media_play_pause': ['playpause'],
    'media_next': ['nexttrack'],
    'media_prev': ['prevtrack'],
    'volume_up': ['volumeup'],
    'volume_down': ['volumedown'],
    'mute': ['volumemute']
}

# Colors (BGR format)
COLORS = {
    'primary': (255, 0, 255),      # Magenta
    'secondary': (0, 255, 0),      # Green
    'accent': (0, 255, 255),       # Yellow
    'text': (255, 255, 255),       # White
    'background': (0, 0, 0),       # Black
    'success': (0, 255, 0),        # Green
    'warning': (0, 165, 255),      # Orange
    'error': (0, 0, 255)           # Red
}
