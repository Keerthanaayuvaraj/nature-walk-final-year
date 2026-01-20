# config.py
"""
Configuration settings for Forest Therapy Game
"""

# === GAME SETTINGS ===
GAME_DURATION = 300  # 5 minutes in seconds
FOREST_SIZE = 100    # Size of forest area
TREE_COUNT = 150     # Number of trees
ANIMAL_COUNT = 8     # Number of animals (deer, bunnies)

# === PLAYER SETTINGS ===
MOVEMENT_SPEED = 5
MOUSE_SENSITIVITY = 40
FOV = 90  # Field of view

# === VISUAL SETTINGS ===
FOG_DENSITY = 0.05  # Creates atmospheric depth
# Colors defined as RGB tuples (will be converted in main.py)
SKY_COLOR = (135, 206, 235)  # Light blue sky
GROUND_COLOR = (34, 139, 34)  # Forest green

# === RELAXING PROMPTS ===
# These appear at timed intervals during gameplay
PROMPTS = [
    "Take a deep breath... Feel the fresh forest air",
    "Notice the gentle sounds around you",
    "You are safe here. Let your shoulders relax",
    "Feel the ground beneath your feet",
    "Listen to the peaceful rhythm of nature",
    "You are doing wonderfully. Keep exploring",
    "Notice how the light filters through the trees",
    "There's no rush. Move at your own pace",
    "Feel the calm energy of this sacred space",
    "You deserve this moment of peace"
]

# === DATA LOGGING SETTINGS ===
LOG_INTERVAL = 2  # Log position every 2 seconds
LOG_DIRECTORY = "session_logs"

# === AUDIO SETTINGS ===
AMBIENT_VOLUME = 0.3
ENABLE_WATER_SOUNDS = True
ENABLE_BIRD_SOUNDS = True