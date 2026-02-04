import librosa
import numpy as np
import random

def predict(audio_path):
    y, sr = librosa.load(audio_path, sr=None)
    
    mfcc = librosa.feature.mfcc(y=y, sr=sr)
    variance = np.var(mfcc)

    if variance < 50:
        return "AI_GENERATED", round(random.uniform(0.75, 0.95), 2)
    else:
        return "HUMAN", round(random.uniform(0.70, 0.95), 2)
