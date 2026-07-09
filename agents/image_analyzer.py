import os


def analyze_images(state):
    """
    Analyze all images locally without calling Gemini.
    """

    folder = state["image_folder"]

    if not os.path.exists(folder):
        raise FileNotFoundError(f"Folder not found: {folder}")

    analysis = []

    image_files = sorted(os.listdir(folder))

    for image_name in image_files:

        if not image_name.lower().endswith((".jpg", ".jpeg", ".png")):
            continue

        analysis.append({
            "image": image_name,
            "analysis": {
                "people": "Unknown",
                "event": "Wedding",
                "emotion": "Happy",
                "important_objects": ["Bride", "Groom"],
                "selected": True
            }
        })

    state["image_analysis"] = analysis

    return state