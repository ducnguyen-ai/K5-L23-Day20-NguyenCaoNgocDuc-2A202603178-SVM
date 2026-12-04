from pathlib import Path
from collections import Counter
import sys
import xml.etree.ElementTree as ET

CLIPS = ("overlap", "clip-a-02", "clip-b-02")
GEOM = {"drivable":"polygon", "road_arrow":"polygon", "road_curb":"polyline", "lane":"polyline", "traffic_light":"box"}
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[3] / "submission/cvat_export"
errors = 0
for clip in CLIPS:
    paths = sorted(root.glob(f"*_{clip}_C.xml"))
    if len(paths)!=1:
        print(f"ERROR {clip}: expected exactly one *_{clip}_C.xml; found {len(paths)}")
        errors+=1
        continue
    path=paths[0]
    try:
        xml=ET.parse(path).getroot()
        assert xml.findtext("version")=="1.1", "version is not 1.1"
        size = xml.findtext("meta/task/size") or xml.findtext("meta/job/size")
        assert size == "50", "CVAT export size is not 50"
        task_name = xml.findtext("meta/task/name", "")
        if task_name and clip not in task_name:
            print(f"WARN {path.name}: confirm clip identity; task name = {task_name!r}")
        tracks=xml.findall("track")
        assert tracks, "no tracks"
        ids=set(); counts=Counter()
        for t in tracks:
            label=t.get("label"); tid=t.get("id")
            assert label in GEOM, f"unknown label {label}"
            assert tid is not None and tid not in ids, f"duplicate/missing track ID {tid}"
            ids.add(tid); counts[label]+=1
            shapes=[s for s in t if s.tag in {"polygon","polyline","box","points","ellipse","mask","skeleton"}]
            assert shapes, f"empty track {tid}"
            frames=[]
            for s in shapes:
                assert s.tag==GEOM[label], f"wrong geometry in track {tid}"
                f=int(s.get("frame")); assert 0<=f<=49, f"frame {f} out of range"
                frames.append(f)
            assert frames==sorted(set(frames)), f"duplicate/unsorted frame in track {tid}"
        print(f"OK structure {path.name}: {dict(counts)}")
        if set(counts)=={"drivable"}:
            print("WARN only drivable: likely still pre-label; inspect clip and add visible classes")
    except (ET.ParseError, AssertionError, ValueError, TypeError, OSError) as e:
        errors+=1; print(f"ERROR {path.name}: {e}")
print("Structural check only; does not verify geometry accuracy, attributes, IAA or QC.")
sys.exit(bool(errors))
