from pydantic import BaseModel
from typing import List


class VideoIntent(BaseModel):
    pacing: str
    visual_style: str
    caption_tone: str
    transition_preference: str


class ImageAnalysis(BaseModel):
    image_name: str
    event: str
    people: int
    emotion: str
    selected: bool


class StoryboardScene(BaseModel):
    image_name: str
    caption: str
    duration: int
    transition: str


class Storyboard(BaseModel):
    scenes: List[StoryboardScene]


class CompilerResult(BaseModel):
    success: bool
    error_message: str