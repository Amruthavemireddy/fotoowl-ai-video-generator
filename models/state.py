from typing import TypedDict, List, Dict, Any


class VideoIntent(TypedDict):
    style: str
    pace: str
    tone: str
    caption_style: str
    transition: str


class ImageAnalysis(TypedDict):
    image: str
    analysis: Dict[str, Any]


class PipelineState(TypedDict):
    # ---------- INPUT ----------
    user_prompt: str
    image_folder: str

    # ---------- INTENT ----------
    video_intent: VideoIntent

    # ---------- IMAGE ANALYSIS ----------
    image_analysis: List[ImageAnalysis]

    # ---------- STORYBOARD ----------
    storyboard: Any

    # ---------- REMOTION ----------
    remotion_script: str

    # ---------- COMPILER ----------
    compile_success: bool
    compile_error: str
    retry_count: int

    # ---------- OUTPUT ----------
    output_video: str