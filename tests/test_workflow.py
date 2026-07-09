from unittest.mock import patch
from graph.workflow import graph


def test_pipeline():

    state = {
        "user_prompt": "Cinematic wedding reel",
        "image_folder": "data/images",
        "video_intent": {},
        "image_analysis": [],
        "storyboard": {},
        "remotion_script": "",
        "compile_success": False,
        "compile_error": "",
        "retry_count": 0,
        "output_video": ""
    }

    with patch("agents.intent_parser.flash_model.generate_content"):

        result = graph.invoke(state)

        assert result is not None