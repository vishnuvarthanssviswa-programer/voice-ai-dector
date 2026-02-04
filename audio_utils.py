import base64
import os
import uuid

def decode_audio(base64_audio):
    audio_bytes = base64.b64decode(base64_audio)

    os.makedirs("received_audio", exist_ok=True)

    filename = f"received_audio/{uuid.uuid4()}.mp3"
    with open(filename, "wb") as f:
        f.write(audio_bytes)

    return filename
