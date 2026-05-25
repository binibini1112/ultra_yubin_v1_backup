# Ultra Yubin V1 Demo Restore Notes

This repository is intended to back up the files required to run the final demo:

```bash
cd ~/ultra_yubin_v1
./run_demo_pl_drive.sh
```

## Required Hardware

- Jetson Orin Nano
- Ultra96-V2 reachable at `192.168.3.1`
- ReSpeaker 4 Mic Array, normally `plughw:1,0`
- U2D2 and Dynamixel pan/tilt connected on the Ultra96 side
- USB camera

## External Runtime Dependency

The demo scripts use the existing Jetson virtual environment:

```text
/home/jetson/yubin/.venv/bin/python3
```

This virtual environment is not committed to Git. If the SD card is replaced,
recreate the environment or restore it from a separate system backup.

## Included Critical Artifacts

- Jetson source code under `jetson/`
- Ultra96 PS/PL source code under `hardware/`
- Deployment and diagnostic scripts under `tools/`
- Final YOLO/TensorRT model under `models/`
- Drone audio detector under `model/`
- Audio direction models:
  - Junyoung default model under `models/audio_direction/junyoung_cnn6/`
  - JH model 1 under `jhmodle/`
  - JH model 2 under `audio_angle_experiment_outputs_tflite/`
  - JH model 3/bgtest under `audio_angle_experiment_outputs_tflite_bgtest/`
- Ultra96 bitstream and HWH under `bitstream/`

## Intentionally Excluded

Large generated files are intentionally excluded from Git:

- `records/`
- `recordings/`
- `benchmark_logs/`
- `*.mp4`
- `*.wav`
- `*.part_*`

These are useful for experiments, but they are not required to restore the final
demo and make the Git repository too large.
