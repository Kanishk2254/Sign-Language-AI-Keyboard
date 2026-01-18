import mediapipe
import os

print("--- DEBUG INFO ---")
try:
    print(f"MediaPipe is loading from: {mediapipe.__file__}")
except AttributeError:
    print("MediaPipe has no __file__ attribute (this is bad).")

print(f"Files in current folder: {os.listdir('.')}")
print("------------------")