from agents.gemini_client import pro_model


def generate_script(state):
    """
    Convert storyboard into a Remotion script.
    """

    prompt = f"""
    Convert this storyboard into a Remotion video script.

    Storyboard:

    {state["storyboard"]}

    Return only code.
    """

    response = pro_model.generate_content(prompt)

    state["remotion_script"] = response.text

    return state