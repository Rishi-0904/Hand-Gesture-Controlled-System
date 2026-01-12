"""
System Controller Module
Controls system functions like volume, brightness, and mouse
"""

import pyautogui
import numpy as np
from typing import Optional, Tuple

# Platform-specific imports
try:
    from ctypes import cast, POINTER
    from comtypes import CLSCTX_ALL
    from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
    VOLUME_AVAILABLE = True
except ImportError:
    VOLUME_AVAILABLE = False

try:
    import screen_brightness_control as sbc
    BRIGHTNESS_AVAILABLE = True
except ImportError:
    BRIGHTNESS_AVAILABLE = False


class SystemController:
    """
    Controls system functions through gestures
    """
    
    def __init__(self):
        """Initialize system controller"""
        pyautogui.FAILSAFE = False
        
        # Initialize volume control (Windows)
        self.volume_control = None
        if VOLUME_AVAILABLE:
            try:
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(
                    IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
                self.volume_control = cast(interface, POINTER(IAudioEndpointVolume))
            except Exception as e:
                print(f"Volume control not available: {e}")
        
        # Screen dimensions
        self.screen_width, self.screen_height = pyautogui.size()
        
        # Smoothing for mouse movement
        self.prev_x, self.prev_y = 0, 0
        self.smoothing = 5
        
    def set_volume(self, level: float):
        """
        Set system volume
        
        Args:
            level: Volume level (0.0 to 1.0)
        """
        if self.volume_control:
            try:
                # Convert to dB range
                min_vol = self.volume_control.GetVolumeRange()[0]
                max_vol = self.volume_control.GetVolumeRange()[1]
                volume_db = min_vol + (max_vol - min_vol) * level
                self.volume_control.SetMasterVolumeLevel(volume_db, None)
            except Exception as e:
                print(f"Error setting volume: {e}")
    
    def get_volume(self) -> float:
        """
        Get current system volume
        
        Returns:
            Volume level (0.0 to 1.0)
        """
        if self.volume_control:
            try:
                min_vol = self.volume_control.GetVolumeRange()[0]
                max_vol = self.volume_control.GetVolumeRange()[1]
                current_vol = self.volume_control.GetMasterVolumeLevel()
                return (current_vol - min_vol) / (max_vol - min_vol)
            except Exception as e:
                print(f"Error getting volume: {e}")
        return 0.5
    
    def set_brightness(self, level: int):
        """
        Set screen brightness
        
        Args:
            level: Brightness level (0 to 100)
        """
        if BRIGHTNESS_AVAILABLE:
            try:
                sbc.set_brightness(level)
            except Exception as e:
                print(f"Error setting brightness: {e}")
    
    def get_brightness(self) -> int:
        """
        Get current screen brightness
        
        Returns:
            Brightness level (0 to 100)
        """
        if BRIGHTNESS_AVAILABLE:
            try:
                brightness = sbc.get_brightness()
                if isinstance(brightness, list):
                    return brightness[0]
                return brightness
            except Exception as e:
                print(f"Error getting brightness: {e}")
        return 50
    
    def move_mouse(self, x: int, y: int, smooth: bool = True):
        """
        Move mouse cursor
        
        Args:
            x: X coordinate
            y: Y coordinate
            smooth: Apply smoothing to movement
        """
        if smooth:
            # Apply smoothing
            current_x = self.prev_x + (x - self.prev_x) / self.smoothing
            current_y = self.prev_y + (y - self.prev_y) / self.smoothing
            self.prev_x, self.prev_y = current_x, current_y
        else:
            current_x, current_y = x, y
        
        try:
            pyautogui.moveTo(current_x, current_y)
        except Exception as e:
            print(f"Error moving mouse: {e}")
    
    def click(self, button: str = 'left'):
        """
        Perform mouse click
        
        Args:
            button: Mouse button ('left', 'right', 'middle')
        """
        try:
            pyautogui.click(button=button)
        except Exception as e:
            print(f"Error clicking: {e}")
    
    def scroll(self, amount: int):
        """
        Scroll mouse wheel
        
        Args:
            amount: Scroll amount (positive = up, negative = down)
        """
        try:
            pyautogui.scroll(amount)
        except Exception as e:
            print(f"Error scrolling: {e}")
    
    def press_key(self, key: str):
        """
        Press a keyboard key
        
        Args:
            key: Key to press
        """
        try:
            pyautogui.press(key)
        except Exception as e:
            print(f"Error pressing key: {e}")
    
    def hotkey(self, *keys):
        """
        Press multiple keys simultaneously
        
        Args:
            keys: Keys to press together
        """
        try:
            pyautogui.hotkey(*keys)
        except Exception as e:
            print(f"Error pressing hotkey: {e}")
    
    def map_to_screen(self, x: int, y: int, 
                      frame_width: int, frame_height: int,
                      flip: bool = True) -> Tuple[int, int]:
        """
        Map hand coordinates to screen coordinates
        
        Args:
            x: Hand x coordinate
            y: Hand y coordinate
            frame_width: Camera frame width
            frame_height: Camera frame height
            flip: Flip x coordinate for mirror effect
            
        Returns:
            Tuple of (screen_x, screen_y)
        """
        if flip:
            x = frame_width - x
        
        screen_x = np.interp(x, [0, frame_width], [0, self.screen_width])
        screen_y = np.interp(y, [0, frame_height], [0, self.screen_height])
        
        return int(screen_x), int(screen_y)
