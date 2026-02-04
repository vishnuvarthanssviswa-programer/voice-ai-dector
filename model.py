import librosa
import numpy as np
import random

def predict(audio_path):
    y, sr = librosa.load(audio_path, sr=None)
    
    mfcc = librosa.feature.mfcc(y=y, sr=sr)
    variance = np.var(mfcc)

    if variance < 50:
        return "AI_GENERATED", confidence
    else:
        return "HUMAN", confidence

