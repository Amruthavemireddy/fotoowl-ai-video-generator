import json

from agents.gemini_client import pro_model
from rag.retrieve import retrieve_style


def create_storyboard(state):
    """
    Generate storyboard using image analysis,
    video intent and RAG style guide.
    """

    style = state["video_intent"]["visual_style"]

    style_context = retrieve_style(style)

    prompt = f"""
You are an expert video editor.

Use the following style guide while creating the storyboard.

STYLE GUIDE
------------
{style_context}

VIDEO INTENT
------------
{json.dumps(state["video_intent"], indent=2)}

IMAGE ANALYSIS
--------------
{json.dumps(state["image_analysis"][:12], indent=2)}

Create ONLY valid JSON.

Return exactly this structure:

{{
    "selected_images": [
        "image1.jpg",
        "image2.jpg"
    ],

    "storyboard": [
        {{
            "scene_number": 1,
            "image": "image1.jpg",
            "caption": "",
            "transition_in": "",
            "transition_out": "",
            "duration": 5
        }}
    ]
}}

Do not return markdown.
Do not use ```json.
Return only valid JSON.
"""

    response = pro_model.generate_content(prompt)

    try:
        storyboard = json.loads(response.text)
    except Exception:
        storyboard = response.text

    state["storyboard"] = storyboard

    return state