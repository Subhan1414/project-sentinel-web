# app/nlp_detector.py
import re
from datetime import datetime

class SocialEngineeringDetector:
    def __init__(self):
        self.malicious_patterns = [
            r'urgent.*required',
            r'password.*expir',
            r'click.*here',
            r'verify.*account',
            r'limited.*time',
            r'bank.*details',
            r'security.*alert',
            r'account.*suspended',
            r'won.*prize',
            r'free.*gift'
        ]
        
    def detect_social_engineering(self, text):
        """Detect social engineering attempts using NLP"""
        if not text:
            return {
                'is_malicious': False,
                'confidence': 0,
                'red_flags': [],
                'risk_level': 'LOW'
            }
            
        red_flags = []
        for pattern in self.malicious_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                red_flags.append(pattern)
                
        confidence = min(100, len(red_flags) * 25)  # 25% per red flag, max 100%
        
        if len(red_flags) > 2:
            risk_level = 'CRITICAL'
        elif len(red_flags) > 1:
            risk_level = 'HIGH'
        elif len(red_flags) > 0:
            risk_level = 'MEDIUM'
        else:
            risk_level = 'LOW'
                
        return {
            'is_malicious': len(red_flags) > 0,
            'confidence': confidence,
            'red_flags': red_flags,
            'risk_level': risk_level,
            'timestamp': datetime.now().isoformat()
        }

social_engineering_detector = SocialEngineeringDetector()