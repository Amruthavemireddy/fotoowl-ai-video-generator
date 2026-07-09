# 📸 FotoOwl AI Video Generator

An AI-powered multi-agent pipeline that automatically converts a folder of event images into a storyboard and Remotion video using LangGraph orchestration and Gemini.

---

# Features

- Multi-Agent LangGraph Pipeline
- Image Analysis
- Intent Parsing
- Storyboard Generation
- Remotion Script Generation
- Compiler & Retry Loop
- Video Rendering
- RAG-based Context Retrieval
- Multi-model Routing
- Structured Pipeline State

---

# Project Architecture

```mermaid
graph TD

A[User Prompt + Images]

-->B(Intent Parser)

B-->C(Image Analyzer)

C-->D(Storyboard Writer)

D-->E(Script Generator)

E-->F(Compiler)

F--Compile Success-->G(Renderer)

F--Compile Failed-->E

G-->H(Output Video)
```

---

# Folder Structure

```
fotoowl-ai-video-generator/

agents/
compiler.py
gemini_client.py
image_analyzer.py
intent_parser.py
renderer.py
script_generator.py
storyboard_writer.py

graph/
workflow.py

models/
schemas.py
state.py

rag/
ingest.py
retrieve.py

data/
images/
styles/
remotion_docs/

tests/

output/

main.py
README.md
requirements.txt
```

---

# Pipeline

## 1. Intent Parser

Converts the user's prompt into structured video intent.

Example

```
Prompt

↓

VideoIntent

{
 pacing
 visual_style
 caption_tone
 transition_preference
}
```

---

## 2. Image Analyzer

Analyzes every image using Gemini Vision.

Extracts

- Event
- Emotion
- Objects
- People
- Selection Score

---

## 3. Storyboard Writer

Retrieves style guide using RAG.

Produces

- Selected Images
- Captions
- Scene Order
- Timing
- Transitions

---

## 4. Script Generator

Retrieves Remotion API examples from the vector database.

Generates

- Remotion Composition
- Animations
- Text
- Timing

---

## 5. Compiler

Attempts compilation.

If compilation fails

Compiler Error

↓

Script Generator

↓

New Script

↓

Retry

Maximum retry count prevents infinite loops.

---

## 6. Renderer

Generates

```
output/final_video.mp4
```

---

# LangGraph State

Shared PipelineState

Contains

- User Prompt
- Image Folder
- Video Intent
- Image Analysis
- Storyboard
- Remotion Script
- Compile Status
- Retry Count
- Output Video

---

# RAG Design

Two document collections are used.

## Style Collection

Contains

- Cinematic
- Wedding
- Corporate
- Upbeat

Used by

Storyboard Writer

---

## Remotion Collection

Contains

- Sequence
- Img
- Text
- Transition
- Animation examples

Used by

Script Generator

Compiler Retry

---

# Chunking Strategy

Style Guides

Small semantic chunks.

Remotion Docs

API snippet chunks.

This improves retrieval relevance.

---

# Multi Model Routing

| Agent | Model | Reason |
|--------|--------|--------|
| Intent Parser | Gemini Flash | Fast JSON extraction |
| Image Analyzer | Gemini Flash | Fast vision analysis |
| Storyboard Writer | Gemini Pro | Better storytelling |
| Script Generator | Gemini Pro | Better code generation |
| Compiler | Gemini Flash | Fast retry loop |

---

# Retry Logic

Compiler

↓

Compile

↓

Success

↓

Renderer

OR

Failure

↓

Pass Error

↓

Script Generator

↓

Retry

Maximum retry count prevents infinite retry loops.

---

# Running

Install

pip install -r requirements.txt


Run


python main.py


Outputs are stored inside

```
output/
```
## Run Remotion



````md
```bash
cd remotion-app
npm install
npm run dev

To render the final video:

```bash
npx remotion render
```

---

# Tests

```
pytest
```

Mocked LLM tests are included.

No API key required.

---

# Environment Variables

Create

```
.env
```

Add

```
GEMINI_API_KEY=YOUR_API_KEY
```

---

# Known Limitations

- Simple slideshow rendering
- Limited transition effects
- Basic retry strategy
- Small RAG document collection

---

# Future Improvements

- Audio generation
- Face clustering
- Better image ranking
- Dynamic pacing
- More advanced Remotion animations
- Multi-language captions

---

# Tech Stack

- Python
- LangGraph
- Gemini
- ChromaDB
- Remotion
- TypeScript
- Node.js