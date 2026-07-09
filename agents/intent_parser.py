import json

from agents.gemini_client import flash_model
from models.schemas import VideoIntent


def parse_intent(state):
    prompt = f"""
You are an AI that extracts video editing intent.

Return ONLY valid JSON.

User Prompt:
{state["user_prompt"]}

JSON format:

{{
  "pacing": "",
  "visual_style": "",
  "caption_tone": "",
  "transition_preference": ""
}}
"""

    response = flash_model.generate_content(prompt)

    try:
        data = json.loads(response.text)

        intent = VideoIntent(**data)

    except Exception:

        intent = VideoIntent(
            pacing="medium",
            visual_style="cinematic",
            caption_tone="emotional",
            transition_preference="fade"
        )

    state["video_intent"] = intent.model_dump()

    return state