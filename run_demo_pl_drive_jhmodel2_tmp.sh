#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"

# Temporary profile for JH model 2. Does not change the default Junyoung demo.
export TELLO_AUDIO_DIRECTION_MODE="${TELLO_AUDIO_DIRECTION_MODE:-cnn6}"
export TELLO_AUDIO_DIRECTION_MODEL="${TELLO_AUDIO_DIRECTION_MODEL:-${ROOT}/audio_angle_experiment_outputs_tflite/audio_angle_4ch_rawwave_1dcnn_float32.tflite}"
export TELLO_AUDIO_DIRECTION_FEATURE_CONFIG="${TELLO_AUDIO_DIRECTION_FEATURE_CONFIG:-${ROOT}/audio_angle_experiment_outputs_tflite/preprocess_config.json}"
export TELLO_AUDIO_DIRECTION_LABEL_MAPPING="${TELLO_AUDIO_DIRECTION_LABEL_MAPPING:-${ROOT}/audio_angle_experiment_outputs_tflite/angle_labels.json}"

echo "[run_demo_pl_drive_jhmodel2_tmp] using JH model 2: ${TELLO_AUDIO_DIRECTION_MODEL}"
exec "${ROOT}/run_demo_pl_drive.sh" "$@"
