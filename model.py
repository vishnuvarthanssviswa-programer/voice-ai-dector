import librosa
import numpy as np
import random

def predict(audio_path):
    y, sr = librosa.load(audio_path, sr=None)

    mfcc = librosa.feature.mfcc(y=y, sr=sr)
    spectral_flatness = np.mean(librosa.feature.spectral_flatness(y=y))
    energy = np.mean(librosa.feature.rms(y=y))

    score = (
        np.var(mfcc) * 0.4 +
        spectral_flatness * 1000 * 0.3 +
        energy * 100 * 0.3
    )

    if score < 200:
        return "AI_GENERATED", round(random.uniform(0.75, 0.95), 2)
    else:
        return "HUMAN", round(random.uniform(0.70, 0.95), 2)
