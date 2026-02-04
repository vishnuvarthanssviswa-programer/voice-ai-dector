 AI vs Human Voice Detection API
     Problem Overview

This project provides a REST API that detects whether a given voice sample is AI-generated or spoken by a real human.
The API accepts Base64-encoded MP3 audio, analyzes voice characteristics, and returns a classification result with confidence score.

The solution is designed to be language-agnostic and supports multiple Indian languages.

---->Features

Detects AI_GENERATED vs HUMAN voice

Supports 5 languages:

Tamil

English

Hindi

Malayalam

Telugu

Accepts Base64-encoded MP3 audio

Returns structured JSON response

Secured using API Key authentication

Built using FastAPI

No hard-coding

No external AI detection APIs used

-----> Tech Stack

Backend: Python, FastAPI

Audio Processing: librosa, numpy

Machine Learning: Feature-based analysis

Deployment: Render

Authentication: API Key (Header-based)