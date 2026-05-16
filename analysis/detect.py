import sys, json
from scenedetect import detect, ContentDetector, AdaptiveDetector

ref = sys.argv[1]
# ContentDetector with a sensible threshold for fast-cut social video
scenes = detect(ref, ContentDetector(threshold=27.0, min_scene_len=8))
out = []
for i,(s,e) in enumerate(scenes):
    out.append({
        "i": i+1,
        "start": round(s.get_seconds(),3),
        "end": round(e.get_seconds(),3),
        "dur": round(e.get_seconds()-s.get_seconds(),3),
    })
print(json.dumps({"count": len(out), "scenes": out}, indent=0))
