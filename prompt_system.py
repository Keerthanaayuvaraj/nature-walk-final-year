# prompt_system.py
"""
Manages relaxing prompts that appear during therapy session
"""

from ursina import *
import random

class PromptSystem:
    def __init__(self, prompts_list, logger):
        self.prompts = prompts_list
        self.logger = logger
        self.current_prompt_index = 0
        self.prompt_timer = 0
        self.prompt_duration = 6  # How long each prompt stays visible
        self.prompt_interval = 30  # Show new prompt every 30 seconds
        self.time_since_last_prompt = 0
        self.prompt_visible = False
        
        # Create prompt text entity
        self.prompt_text = Text(
            text='',
            origin=(0, 0),
            position=(0, 0.4),  # Top center of screen
            scale=1.5,
            color=color.white,
            background=True,
            enabled=False
        )
        
        # Create subtle background for better readability
        self.prompt_bg = Entity(
            model='quad',
            color=color.rgba(0, 0, 0, 150),
            scale=(1.6, 0.15),
            position=(0, 0.4, -1),
            enabled=False
        )
    
    def update(self, dt):
        """Update prompt system each frame"""
        self.time_since_last_prompt += dt
        
        # Show new prompt if interval reached
        if not self.prompt_visible and self.time_since_last_prompt >= self.prompt_interval:
            self.show_prompt()
        
        # Hide prompt after duration
        if self.prompt_visible:
            self.prompt_timer += dt
            
            # Fade effect
            if self.prompt_timer >= self.prompt_duration - 1:
                # Fade out in last second
                fade_amount = 1 - (self.prompt_timer - (self.prompt_duration - 1))
                self.prompt_text.color = color.rgba(255, 255, 255, fade_amount * 255)
            
            if self.prompt_timer >= self.prompt_duration:
                self.hide_prompt()
    
    def show_prompt(self):
        """Display a relaxing prompt"""
        if self.current_prompt_index < len(self.prompts):
            prompt = self.prompts[self.current_prompt_index]
        else:
            # Loop back or show random prompts
            prompt = random.choice(self.prompts)
        
        self.prompt_text.text = prompt
        self.prompt_text.enabled = True
        self.prompt_bg.enabled = True
        self.prompt_text.color = color.white
        self.prompt_visible = True
        self.prompt_timer = 0
        self.time_since_last_prompt = 0
        
        # Log prompt display
        self.logger.log_interaction('prompt_displayed', {'prompt': prompt})
        
        # Move to next prompt
        self.current_prompt_index += 1
    
    def hide_prompt(self):
        """Hide the prompt"""
        duration_shown = self.prompt_timer
        
        # Log how long prompt was visible
        self.logger.log_prompt_view(self.prompt_text.text, duration_shown)
        
        self.prompt_text.enabled = False
        self.prompt_bg.enabled = False
        self.prompt_visible = False
    
    def show_welcome_message(self):
        """Show initial welcome message"""
        self.prompt_text.text = "Welcome to your peaceful forest sanctuary"
        self.prompt_text.enabled = True
        self.prompt_bg.enabled = True
        self.prompt_text.color = color.white
        invoke(self.hide_prompt, delay=4)  # Show for 4 seconds
    
    def show_end_message(self):
        """Show session end message"""
        self.prompt_text.text = "Your session is complete. You did beautifully."
        self.prompt_text.enabled = True
        self.prompt_bg.enabled = True
        self.prompt_text.color = color.rgba(100, 255, 100, 255)  # Gentle green
        self.prompt_text.scale = 2