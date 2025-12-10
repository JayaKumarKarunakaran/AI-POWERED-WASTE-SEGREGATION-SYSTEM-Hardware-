# Project_Bin — AI-Powered Waste Segregation (Hardware)

This folder contains the hardware-side scripts, YOLO model files, and a Python virtual environment used to run camera streaming and object detection.

## Important files
- `yolo_stream.py` — Main streaming script that runs the YOLO model on a camera or video feed and streams/handles detections.
- `servc.py` — Service-style script for running detection as a backend (check file for usage).
- `test_camera.py` — Simple camera test script to verify camera access and frame capture.
- `yolov8n.pt`, `last.pt`, `best1.pt` — Model weights used by the scripts.
- `requirements.txt` — Python dependencies to install.
- `yolovenv/` — Provided virtual environment (optional to use).

## Quick Setup (Windows PowerShell)
1. Option A — Use the provided virtualenv (quick):

   ```powershell
   # Activate the provided virtualenv
   .\yolovenv\Scripts\Activate.ps1
   ```

   Then install missing packages (if needed):

   ```powershell
   pip install -r requirements.txt
   ```

2. Option B — Create and use a fresh virtualenv (recommended):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

## Running `yolo_stream.py`
- Default invocation (runs camera 0 with default weights if script coded that way):

```powershell
# From inside Project_Bin
python .\yolo_stream.py
```

- Example with an explicit model and camera index (if the script accepts CLI args):

```powershell
python .\yolo_stream.py --model .\yolov8n.pt --camera 0 --conf 0.25
```

(Check the top of `yolo_stream.py` for supported command-line flags. If it does not parse arguments, open the file and edit the `MODEL_PATH` or camera index variables.)

## Quick camera test
If you have camera access problems, run:

```powershell
python .\test_camera.py
```

This helps verify the camera index and permissions.

## Notes about models
- `yolov8n.pt` is the smaller YOLOv8 Nano model — fast but less accurate.
- `best1.pt` / `last.pt` may be project-specific trained weights. Ensure the script points to the correct file.

## Troubleshooting
- If `ImportError` occurs, ensure the virtualenv is active and dependencies are installed (`pip install -r requirements.txt`).
- If `git add .` or committing fails from the parent folder, see the parent `README.md` about a nested `.git` in `AI-POWERED-WASTE-SEGREGATION-SYSTEM-Hardware-`.
- If camera is not found, try other indexes (`0`, `1`, `2`) or test with a video file.

## Customization
- Edit `yolo_stream.py` to change output behavior (e.g., save detections, stream to a web endpoint, or change classes to detect).
- Add a small config file (e.g., `config.yaml`) if you prefer not to hardcode paths in the script.

## Committing this README
From the parent repo root run:

```powershell
# from C:\Users\Jayakumar K\Downloads\proj Hardware
git add AI-POWERED-WASTE-SEGREGATION-SYSTEM-Hardware-\Project_Bin\README.md
git commit -m "Add Project_Bin README with usage instructions"
```

If you want, I can commit and push this for you (I can run the git commands here). Otherwise run the commands above.

---

