"""
Gesture Recognition Module
Recognizes hand gestures based on finger positions and hand landmarks
"""

import numpy as np
from typing import List, Dict, Optional


class GestureRecognizer:
    """
    Recognizes various hand gestures
    """
    
    def __init__(self):
        """Initialize gesture recognizer"""
        self.gesture_names = {
            'fist': 'Fist',
            'palm': 'Palm Open',
            'thumbs_up': 'Thumbs Up',
            'thumbs_down': 'Thumbs Down',
            'peace': 'Peace Sign',
            'pointing': 'Pointing',
            'pinch': 'Pinch',
            'ok': 'OK Sign',
            'rock': 'Rock Sign',
            'call_me': 'Call Me',
            'none': 'No Gesture'
        }
        
    def recognize(self, fingers: List[int], landmark_list: List) -> str:
        """
        Recognize gesture based on finger states
        
        Args:
            fingers: List of 5 binary values [thumb, index, middle, ring, pinky]
            landmark_list: List of hand landmarks
            
        Returns:
            Gesture name
        """
        if len(fingers) != 5 or len(landmark_list) == 0:
            return 'none'
        
        # Count fingers up
        fingers_count = fingers.count(1)
        
        # Fist - all fingers down
        if fingers_count == 0:
            return 'fist'
        
        # Palm open - all fingers up
        if fingers_count == 5:
            return 'palm'
        
        # Thumbs up - only thumb up
        if fingers == [1, 0, 0, 0, 0]:
            return 'thumbs_up'
        
        # Thumbs down - only thumb down (inverted)
        if fingers == [0, 0, 0, 0, 0] and landmark_list[4][2] > landmark_list[3][2]:
            return 'thumbs_down'
        
        # Peace sign - index and middle up
        if fingers == [0, 1, 1, 0, 0]:
            return 'peace'
        
        # Pointing - only index up
        if fingers == [0, 1, 0, 0, 0]:
            return 'pointing'
        
        # OK sign - thumb and index forming circle
        if fingers == [1, 1, 0, 0, 0]:
            # Check if thumb and index are close
            thumb_tip = landmark_list[4]
            index_tip = landmark_list[8]
            distance = np.hypot(thumb_tip[1] - index_tip[1], thumb_tip[2] - index_tip[2])
            if distance < 40:
                return 'ok'
        
        # Rock sign - index and pinky up
        if fingers == [0, 1, 0, 0, 1]:
            return 'rock'
        
        # Call me - thumb and pinky up
        if fingers == [1, 0, 0, 0, 1]:
            return 'call_me'
        
        return 'none'
    
    def get_gesture_name(self, gesture_id: str) -> str:
        """
        Get human-readable gesture name
        
        Args:
            gesture_id: Gesture identifier
            
        Returns:
            Human-readable name
        """
        return self.gesture_names.get(gesture_id, 'Unknown')
    
    def detect_pinch(self, landmark_list: List, threshold: float = 40) -> bool:
        """
        Detect pinch gesture (thumb and index finger close together)
        
        Args:
            landmark_list: List of hand landmarks
            threshold: Distance threshold for pinch detection
            
        Returns:
            True if pinch detected
        """
        if len(landmark_list) < 9:
            return False
        
        thumb_tip = landmark_list[4]
        index_tip = landmark_list[8]
        distance = np.hypot(thumb_tip[1] - index_tip[1], thumb_tip[2] - index_tip[2])
        
        return distance < threshold
    
    def detect_swipe(self, 
                     current_pos: List[int], 
                     previous_pos: List[int], 
                     threshold: int = 50) -> Optional[str]:
        """
        Detect swipe direction
        
        Args:
            current_pos: Current hand position [x, y]
            previous_pos: Previous hand position [x, y]
            threshold: Minimum distance for swipe detection
            
        Returns:
            Swipe direction ('left', 'right', 'up', 'down') or None
        """
        if not current_pos or not previous_pos:
            return None
        
        dx = current_pos[0] - previous_pos[0]
        dy = current_pos[1] - previous_pos[1]
        
        # Check if movement is significant
        if abs(dx) < threshold and abs(dy) < threshold:
            return None
        
        # Determine primary direction
        if abs(dx) > abs(dy):
            return 'right' if dx > 0 else 'left'
        else:
            return 'down' if dy > 0 else 'up'
