import cv2 #OpenCV - reads video frames and image processing
import numpy as np #math operations on arrays of pixel data
import json #for saving analytics output as JSON files
import os #file path handling
import sys #system-level stuff like exiting on errors
from scenedetect import open_video, SceneManager
from scenedetect.detectors import ContentDetector, AdaptiveDetector

def detect_scenes(video_path, threshold=27):
    """
    Detect scene cuts in a video.
    Returns a list of scenes with start/end timestamps
    """
    video = open_video(video_path)
    scene_manager = SceneManager()
    scene_manager.add_detector(ContentDetector(threshold=threshold, min_scene_len=15))

    scene_manager.detect_scenes(video, show_progress=True)
    scene_list = scene_manager.get_scene_list()

    scenes = []
    for i, (start, end) in enumerate(scene_list):
        scenes.append({
            "scene_number": i + 1,
            "start_time": round(start.get_seconds(), 2),
            "end_time": round(end.get_seconds(), 2),
            "duration_sec": round((end - start).get_seconds(), 2),
            "start_frame": start.get_frames(),
            "end_frame": end.get_frames(),
        })

    return scenes
if __name__ == "__main__":
    video_path = "test_video.mp4"

    print("Detecting scenes...")
    scenes = detect_scenes(video_path)

    print(f"\nFound {len(scenes)} scene(s):\n")
    for scene in scenes:
        print(f" Scene {scene['scene_number']}: "
              f"{scene['start_time']}s - {scene['end_time']}s "
              f"({scene['duration_sec']}s)")