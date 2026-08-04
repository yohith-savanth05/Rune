from pathlib import Path

# ==========================================================
# PROJECT PATHS
# ==========================================================

# backend/
BACKEND_DIR = Path(__file__).resolve().parents[2]

# backend/app/
APP_DIR = BACKEND_DIR / "app"

# backend/inputs/
INPUTS_DIR = BACKEND_DIR / "inputs"

# backend/outputs/
OUTPUTS_DIR = BACKEND_DIR / "outputs"

VIDEOS_DIR = INPUTS_DIR / "videos"
AUDIO_INPUT_DIR = INPUTS_DIR / "audio"

OUTPUT_AUDIO_DIR = OUTPUTS_DIR / "audio"
OUTPUT_CLIPS_DIR = OUTPUTS_DIR / "clips"
OUTPUT_CAPTIONS_DIR = OUTPUTS_DIR / "captions"
OUTPUT_TRANSCRIPTS_DIR = OUTPUTS_DIR / "transcripts"
OUTPUT_THUMBNAILS_DIR = OUTPUTS_DIR / "thumbnails"
OUTPUT_TEMP_DIR = OUTPUTS_DIR / "temp"
OUTPUT_LOGS_DIR = OUTPUTS_DIR / "logs"

# ==========================================================
# AUDIO SETTINGS
# ==========================================================

AUDIO_SAMPLE_RATE = 16000
AUDIO_CHANNELS = 1
AUDIO_FILENAME = "audio.wav"

# ==========================================================
# WHISPER SETTINGS
# ==========================================================

WHISPER_MODEL = "small"

DEVICE = "cpu"

COMPUTE_TYPE = "int8"

# ==========================================================
# SEGMENTATION SETTINGS
# ==========================================================

WINDOW_SIZE = 20
WINDOW_OVERLAP = 10

# ==========================================================
# OUTPUT SETTINGS
# ==========================================================

MAX_CLIPS = 5

VIDEO_EXTENSION = ".mp4"

SUBTITLE_EXTENSION = ".srt"

# ==========================================================
# CLIP EXTRACTION SETTINGS
# ==========================================================

CLIP_VIDEO_CODEC = "libx264"
CLIP_AUDIO_CODEC = "aac"