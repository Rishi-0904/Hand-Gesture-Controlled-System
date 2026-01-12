"""
Main Application - Hand Gesture Control System
Integrates all modules to create a complete gesture control system
"""

import cv2
import time
import numpy as np
from hand_tracker import HandDetector
from gesture_recognizer import GestureRecognizer
from system_controller import SystemController
import config


class GestureControlApp:
    """
    Main application for hand gesture control
    """
    
    def __init__(self):
        """Initialize the application"""
        print("Initializing Hand Gesture Control System...")
        
        # Initialize modules
        self.detector = HandDetector(
            max_hands=config.MAX_HANDS,
            detection_confidence=config.DETECTION_CONFIDENCE,
            tracking_confidence=config.TRACKING_CONFIDENCE
        )
        self.recognizer = GestureRecognizer()
        self.controller = SystemController()
        
        # Initialize camera
        self.cap = cv2.VideoCapture(config.CAMERA_INDEX)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.FRAME_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)
        self.cap.set(cv2.CAP_PROP_FPS, config.FPS)
        
        # Application state
        self.current_mode = config.DEFAULT_MODE
        self.current_gesture = 'none'
        self.previous_gesture = 'none'
        self.last_gesture_time = 0
        self.previous_hand_pos = None
        
        # FPS calculation
        self.prev_time = 0
        self.fps = 0
        
        # Volume/Brightness control
        self.control_active = False
        
        print("Initialization complete!")
        print(f"Default mode: {self.current_mode}")
        print("\nControls:")
        print("- Press 'q' to quit")
        print("- Press 'm' for Mouse mode")
        print("- Press 'v' for Volume mode")
        print("- Press 'b' for Brightness mode")
        print("- Press 'n' to disable control")
        
    def process_frame(self, img):
        """
        Process a single frame
        
        Args:
            img: Input frame from camera
            
        Returns:
            Processed frame with annotations
        """
        # Find hands
        img = self.detector.find_hands(img, draw=config.SHOW_LANDMARKS)
        landmark_list = self.detector.find_position(img, draw=False)
        
        # Process if hand detected
        if len(landmark_list) > 0:
            # Get finger states
            fingers = self.detector.fingers_up(landmark_list)
            
            # Recognize gesture
            self.current_gesture = self.recognizer.recognize(fingers, landmark_list)
            
            # Get hand center position (wrist)
            hand_center = landmark_list[0][1:3]
            
            # Execute control based on mode
            if self.current_mode == config.ControlMode.MOUSE:
                self.handle_mouse_mode(landmark_list, fingers)
            elif self.current_mode == config.ControlMode.VOLUME:
                self.handle_volume_mode(landmark_list, fingers)
            elif self.current_mode == config.ControlMode.BRIGHTNESS:
                self.handle_brightness_mode(landmark_list, fingers)
            elif self.current_mode == config.ControlMode.MEDIA:
                self.handle_media_mode()
            
            # Handle gesture actions (with cooldown)
            current_time = time.time()
            if (self.current_gesture != self.previous_gesture and 
                current_time - self.last_gesture_time > config.GESTURE_COOLDOWN):
                self.execute_gesture_action(self.current_gesture)
                self.last_gesture_time = current_time
            
            self.previous_gesture = self.current_gesture
            self.previous_hand_pos = hand_center
        
        # Draw UI
        self.draw_ui(img)
        
        return img
    
    def handle_mouse_mode(self, landmark_list, fingers):
        """Handle mouse control mode"""
        # Use index finger tip for cursor position
        index_tip = landmark_list[8]
        
        # Map to screen coordinates
        screen_x, screen_y = self.controller.map_to_screen(
            index_tip[1], index_tip[2],
            config.FRAME_WIDTH, config.FRAME_HEIGHT
        )
        
        # Move mouse if pointing gesture
        if fingers == [0, 1, 0, 0, 0]:  # Pointing
            self.controller.move_mouse(screen_x, screen_y)
        
        # Click if pinch detected
        if self.recognizer.detect_pinch(landmark_list):
            if not self.control_active:
                self.controller.click()
                self.control_active = True
        else:
            self.control_active = False
    
    def handle_volume_mode(self, landmark_list, fingers):
        """Handle volume control mode"""
        # Use distance between thumb and index finger
        length, img, info = self.detector.find_distance(4, 8, landmark_list)
        
        # Map distance to volume (0-100%)
        volume = np.interp(length, 
                          [config.VOLUME_MIN_DISTANCE, config.VOLUME_MAX_DISTANCE],
                          [0, 1])
        volume = np.clip(volume, 0, 1)
        
        # Set volume
        self.controller.set_volume(volume)
        
        # Visual feedback
        cv2.putText(img, f'Volume: {int(volume * 100)}%',
                   (50, 150), cv2.FONT_HERSHEY_SIMPLEX,
                   1, config.COLORS['accent'], 2)
    
    def handle_brightness_mode(self, landmark_list, fingers):
        """Handle brightness control mode"""
        # Use distance between thumb and index finger
        length, img, info = self.detector.find_distance(4, 8, landmark_list)
        
        # Map distance to brightness (0-100%)
        brightness = np.interp(length,
                              [config.BRIGHTNESS_MIN_DISTANCE, config.BRIGHTNESS_MAX_DISTANCE],
                              [0, 100])
        brightness = int(np.clip(brightness, 0, 100))
        
        # Set brightness
        self.controller.set_brightness(brightness)
        
        # Visual feedback
        cv2.putText(img, f'Brightness: {brightness}%',
                   (50, 150), cv2.FONT_HERSHEY_SIMPLEX,
                   1, config.COLORS['accent'], 2)
    
    def handle_media_mode(self):
        """Handle media control mode"""
        if self.current_gesture == 'rock':
            self.controller.hotkey(*config.SHORTCUTS['media_play_pause'])
        elif self.current_gesture == 'peace':
            self.controller.hotkey(*config.SHORTCUTS['media_next'])
    
    def execute_gesture_action(self, gesture):
        """Execute action based on gesture"""
        action = config.GESTURE_ACTIONS.get(gesture)
        
        if action == 'screenshot':
            self.controller.hotkey(*config.SHORTCUTS['screenshot'])
        elif action == 'mouse_mode':
            self.current_mode = config.ControlMode.MOUSE
        elif action == 'brightness_mode':
            self.current_mode = config.ControlMode.BRIGHTNESS
    
    def draw_ui(self, img):
        """Draw user interface elements"""
        # Calculate FPS
        current_time = time.time()
        self.fps = 1 / (current_time - self.prev_time) if self.prev_time > 0 else 0
        self.prev_time = current_time
        
        # Draw mode
        cv2.putText(img, f'Mode: {self.current_mode.upper()}',
                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                   config.FONT_SCALE, config.COLORS['primary'], 
                   config.FONT_THICKNESS)
        
        # Draw gesture
        if config.SHOW_GESTURE_NAME:
            gesture_name = self.recognizer.get_gesture_name(self.current_gesture)
            cv2.putText(img, f'Gesture: {gesture_name}',
                       (10, 70), cv2.FONT_HERSHEY_SIMPLEX,
                       config.FONT_SCALE, config.COLORS['secondary'],
                       config.FONT_THICKNESS)
        
        # Draw FPS
        if config.SHOW_FPS:
            cv2.putText(img, f'FPS: {int(self.fps)}',
                       (10, 110), cv2.FONT_HERSHEY_SIMPLEX,
                       config.FONT_SCALE, config.COLORS['text'],
                       config.FONT_THICKNESS)
    
    def run(self):
        """Main application loop"""
        print("\nStarting camera feed...")
        
        while True:
            success, img = self.cap.read()
            if not success:
                print("Failed to read from camera")
                break
            
            # Flip image horizontally for mirror effect
            img = cv2.flip(img, 1)
            
            # Process frame
            img = self.process_frame(img)
            
            # Display
            cv2.imshow("Hand Gesture Control System", img)
            
            # Handle keyboard input
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('q'):
                print("\nQuitting...")
                break
            elif key == ord('m'):
                self.current_mode = config.ControlMode.MOUSE
                print(f"Switched to {self.current_mode} mode")
            elif key == ord('v'):
                self.current_mode = config.ControlMode.VOLUME
                print(f"Switched to {self.current_mode} mode")
            elif key == ord('b'):
                self.current_mode = config.ControlMode.BRIGHTNESS
                print(f"Switched to {self.current_mode} mode")
            elif key == ord('n'):
                self.current_mode = config.ControlMode.NONE
                print(f"Control disabled")
        
        # Cleanup
        self.cap.release()
        cv2.destroyAllWindows()
        print("Application closed successfully")


def main():
    """Entry point"""
    try:
        app = GestureControlApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
