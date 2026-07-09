from langgraph.graph import StateGraph, END

from models.state import PipelineState

from agents.intent_parser import parse_intent
from agents.image_analyzer import analyze_images
from agents.storyboard_writer import create_storyboard
from agents.script_generator import generate_script
from agents.compiler import compile_script
from agents.renderer import render_video


builder = StateGraph(PipelineState)

builder.add_node("Intent Parser", parse_intent)
builder.add_node("Image Analyzer", analyze_images)
builder.add_node("Storyboard Writer", create_storyboard)
builder.add_node("Script Generator", generate_script)
builder.add_node("Compiler", compile_script)
builder.add_node("Renderer", render_video)

builder.set_entry_point("Intent Parser")

builder.add_edge("Intent Parser", "Image Analyzer")
builder.add_edge("Image Analyzer", "Storyboard Writer")
builder.add_edge("Storyboard Writer", "Script Generator")
builder.add_edge("Script Generator", "Compiler")


def compiler_router(state):

    if state["compile_success"]:
        return "Renderer"

    if state["retry_count"] >= 3:
        return END

    state["retry_count"] += 1
    return "Script Generator"


builder.add_conditional_edges(
    "Compiler",
    compiler_router,
    {
        "Renderer": "Renderer",
        "Script Generator": "Script Generator",
        END: END
    }
)

builder.add_edge("Renderer", END)

graph = builder.compile()