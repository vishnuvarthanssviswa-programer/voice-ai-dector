import base64
import tempfile

def decode_audio(base64_audio):
    audio_bytes = base64.b64decode(base64_audio)
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    temp_file.write(audio_bytes)
    temp_file.close()
    return temp_file.name
