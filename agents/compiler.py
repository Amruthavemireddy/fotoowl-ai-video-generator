def compile_script(state):
    """
    Fake compiler for assignment.
    """

    if "error" in state["remotion_script"].lower():
        state["compile_success"] = False
        state["compile_error"] = "Compilation failed."

    else:
        state["compile_success"] = True
        state["compile_error"] = ""

    return state