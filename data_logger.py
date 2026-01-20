# data_logger.py
"""
Logs player behavior and session data for PPD therapy analysis
"""

import json
import os
from datetime import datetime
import pandas as pd

class SessionLogger:
    def __init__(self, user_id="anonymous"):
        self.user_id = user_id
        self.session_start = datetime.now()
        self.session_data = {
            'user_id': user_id,
            'session_start': self.session_start.isoformat(),
            'positions': [],
            'interactions': [],
            'prompt_responses': [],
            'movement_log': [],
            'pause_events': []
        }
        self.total_distance = 0
        self.last_position = None
        self.movement_count = 0
        self.idle_time = 0
        self.active_time = 0
        
        # Create logs directory if it doesn't exist
        os.makedirs('session_logs', exist_ok=True)
    
    def log_position(self, x, y, z, timestamp):
        """Log player position at intervals"""
        position_data = {
            'timestamp': timestamp,
            'x': round(x, 2),
            'y': round(y, 2),
            'z': round(z, 2)
        }
        self.session_data['positions'].append(position_data)
        
        # Calculate distance traveled
        if self.last_position:
            dx = x - self.last_position[0]
            dz = z - self.last_position[2]
            distance = (dx**2 + dz**2) ** 0.5
            self.total_distance += distance
            
            if distance > 0.1:  # Player is moving
                self.movement_count += 1
        
        self.last_position = (x, y, z)
    
    def log_interaction(self, interaction_type, details=None):
        """Log player interactions (looking at animals, water, etc.)"""
        interaction_data = {
            'timestamp': self.get_elapsed_time(),
            'type': interaction_type,
            'details': details or {}
        }
        self.session_data['interactions'].append(interaction_data)
    
    def log_prompt_view(self, prompt_text, duration_visible):
        """Log when relaxing prompts are displayed"""
        prompt_data = {
            'timestamp': self.get_elapsed_time(),
            'prompt': prompt_text,
            'duration': duration_visible
        }
        self.session_data['prompt_responses'].append(prompt_data)
    
    def log_pause(self, duration):
        """Log pause events"""
        self.session_data['pause_events'].append({
            'timestamp': self.get_elapsed_time(),
            'duration': duration
        })
        self.idle_time += duration
    
    def update_active_time(self, delta_time, is_moving):
        """Update active/idle time tracking"""
        if is_moving:
            self.active_time += delta_time
        else:
            self.idle_time += delta_time
    
    def get_elapsed_time(self):
        """Get elapsed time since session start"""
        return (datetime.now() - self.session_start).total_seconds()
    
    def calculate_metrics(self):
        """Calculate session metrics for therapy evaluation"""
        elapsed = self.get_elapsed_time()
        
        metrics = {
            'total_duration': round(elapsed, 2),
            'total_distance_traveled': round(self.total_distance, 2),
            'movement_count': self.movement_count,
            'active_time': round(self.active_time, 2),
            'idle_time': round(self.idle_time, 2),
            'engagement_ratio': round(self.active_time / elapsed if elapsed > 0 else 0, 2),
            'exploration_score': round((self.total_distance / elapsed) * 10 if elapsed > 0 else 0, 2),
            'interaction_count': len(self.session_data['interactions']),
            'prompts_viewed': len(self.session_data['prompt_responses'])
        }
        
        return metrics
    
    def save_session(self):
        """Save complete session data to file"""
        session_end = datetime.now()
        
        # Calculate final metrics
        metrics = self.calculate_metrics()
        
        # Add session summary
        self.session_data['session_end'] = session_end.isoformat()
        self.session_data['metrics'] = metrics
        
        # Generate filename with timestamp
        filename = f"session_logs/session_{self.user_id}_{self.session_start.strftime('%Y%m%d_%H%M%S')}.json"
        
        # Save as JSON
        with open(filename, 'w') as f:
            json.dump(self.session_data, f, indent=2)
        
        # Also save metrics to CSV for easy analysis
        csv_filename = "session_logs/all_sessions_metrics.csv"
        metrics_df = pd.DataFrame([{
            'user_id': self.user_id,
            'timestamp': self.session_start.isoformat(),
            **metrics
        }])
        
        # Append to existing CSV or create new one
        if os.path.exists(csv_filename):
            metrics_df.to_csv(csv_filename, mode='a', header=False, index=False)
        else:
            metrics_df.to_csv(csv_filename, mode='w', header=True, index=False)
        
        print(f"\n{'='*50}")
        print(f"SESSION SAVED: {filename}")
        print(f"{'='*50}")
        print(f"Duration: {metrics['total_duration']:.1f}s")
        print(f"Distance Traveled: {metrics['total_distance_traveled']:.1f}m")
        print(f"Engagement Ratio: {metrics['engagement_ratio']:.1%}")
        print(f"Exploration Score: {metrics['exploration_score']:.1f}")
        print(f"{'='*50}\n")
        
        return filename, metrics