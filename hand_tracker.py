"""
Hand Tracking Module using MediaPipe
Provides hand detection and landmark extraction functionality
"""

import cv2
import mediapipe as mp
import numpy as np
from typing import List, Tuple, Optional


class HandDetector:
    """
    Hand detector using MediaPipe Hands solution
    """
    
    def __init__(self, 
                 mode=False, 
                 max_hands=2, 
                 detection_confidence=0.5,
                 tracking_confidence=0.5):
        """
        Initialize hand detector
        
        Args:
            mode: Static image mode (False for video)
            max_hands: Maximum number of hands to detect
            detection_confidence: Minimum detection confidence
            tracking_confidence: Minimum tracking confidence
        """
        self.mode = mode
        self.max_hands = max_hands
        self.detection_confidence = detection_confidence
        self.tracking_confidence = tracking_confidence
        
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=self.mode,
            max_num_hands=self.max_hands,
            min_detection_confidence=self.detection_confidence,
            min_tracking_confidence=self.tracking_confidence
        )
        self.mp_draw = mp.solutions.drawing_utils
        self.mp_drawing_styles = mp.solutions.drawing_styles
        
    def find_hands(self, img, draw=True):
        """
        Find hands in image
        
        Args:
            img: Input image (BGR)
            draw: Whether to draw landmarks on image
            
        Returns:
            Image with drawings (if draw=True)
        """
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(img_rgb)
        
        if self.results.multi_hand_landmarks:
            for hand_landmarks in self.results.multi_hand_landmarks:
                if draw:
                    self.mp_draw.draw_landmarks(
                        img,
                        hand_landmarks,
                        self.mp_hands.HAND_CONNECTIONS,
                        self.mp_drawing_styles.get_default_hand_landmarks_style(),
                        self.mp_drawing_styles.get_default_hand_connections_style()
                    )
        return img
    
    def find_position(self, img, hand_no=0, draw=True):
        """
        Find landmark positions for a specific hand
        
        Args:
            img: Input image
            hand_no: Hand index (0 for first hand)
            draw: Whether to draw circles on landmarks
            
        Returns:
            List of landmark positions [(id, x, y), ...]
        """
        landmark_list = []
        
        if self.results.multi_hand_landmarks:
            if hand_no < len(self.results.multi_hand_landmarks):
                hand = self.results.multi_hand_landmarks[hand_no]
                
                for id, lm in enumerate(hand.landmark):
                    h, w, c = img.shape
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    landmark_list.append([id, cx, cy])
                    
                    if draw:
                        cv2.circle(img, (cx, cy), 5, (255, 0, 255), cv2.FILLED)
        
        return landmark_list
    
    def fingers_up(self, landmark_list):
        """
        Detect which fingers are up
        
        Args:
            landmark_list: List of landmark positions
            
        Returns:
            List of 5 binary values [thumb, index, middle, ring, pinky]
        """
        if len(landmark_list) == 0:
            return []
        
        fingers = []
        tip_ids = [4, 8, 12, 16, 20]
        
        # Thumb (special case - check horizontal position)
        if landmark_list[tip_ids[0]][1] > landmark_list[tip_ids[0] - 1][1]:
            fingers.append(1)
        else:
            fingers.append(0)
        
        # Other 4 fingers
        for id in range(1, 5):
            if landmark_list[tip_ids[id]][2] < landmark_list[tip_ids[id] - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)
        
        return fingers
    
    def find_distance(self, p1, p2, landmark_list, img=None, draw=True):
        """
        Find distance between two landmarks
        
        Args:
            p1: First landmark ID
            p2: Second landmark ID
            landmark_list: List of landmark positions
            img: Image to draw on (optional)
            draw: Whether to draw line and circles
            
        Returns:
            Tuple of (distance, image, [x1, y1, x2, y2, cx, cy])
        """
        if len(landmark_list) < max(p1, p2) + 1:
            return 0, img, []
        
        x1, y1 = landmark_list[p1][1], landmark_list[p1][2]
        x2, y2 = landmark_list[p2][1], landmark_list[p2][2]
        cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
        
        if img is not None and draw:
            cv2.circle(img, (x1, y1), 10, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, (x2, y2), 10, (255, 0, 255), cv2.FILLED)
            cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), 3)
            cv2.circle(img, (cx, cy), 8, (255, 0, 255), cv2.FILLED)
        
        length = np.hypot(x2 - x1, y2 - y1)
        
        return length, img, [x1, y1, x2, y2, cx, cy]
