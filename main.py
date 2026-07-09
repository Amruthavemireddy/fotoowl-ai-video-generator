import os
import json

from graph.workflow import graph

initial_state = {
    "user_prompt": "Create a cinematic wedding reel with emotional captions",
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

result = graph.invoke(initial_state)

os.makedirs("output", exist_ok=True)

with open("output/pipeline_result.json", "w", encoding="utf-8") as f:
    json.dump(result, f, indent=4)

with open("output/storyboard.txt", "w", encoding="utf-8") as f:
    f.write(str(result["storyboard"]))

with open("output/remotion_script.tsx", "w", encoding="utf-8") as f:
    f.write(result["remotion_script"])

print("\nOutputs saved inside the output folder.")