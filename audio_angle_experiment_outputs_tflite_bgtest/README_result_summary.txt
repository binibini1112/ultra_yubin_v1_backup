Audio Angle 4ch Raw Waveform 1D-CNN TFLite Result Summary
=========================================================

Task
----
6-class coarse angle classification using ReSpeaker 4-channel raw waveform.

Class mapping
-------------
class 0 = 0 deg
class 1 = 60 deg
class 2 = 120 deg
class 3 = 180 deg
class 4 = 240 deg
class 5 = 300 deg

Input
-----
TFLite input shape: [1, 16000, 4]
Sample rate: 16000 Hz
Clip length: 1.0 sec
Input type: raw waveform
Normalization: per-segment per-channel mean/std normalization

Channel rule
------------
If WAV has 6 channels, use Python channel indices [1,2,3,4].
If WAV has 4 channels, use all channels.
If WAV has fewer than 4 channels, skip/error.

Training
--------
Framework: TensorFlow/Keras
Model: Raw waveform 4ch 1D-CNN
Epochs: 40
Batch size: 128
Optimizer: Adam
Initial LR: 0.001
Best Keras model: best_audio_angle_4ch_rawwave_1dcnn_bgtest.keras

Split policy
------------
source_file_path group split
source_type-aware bucket split
background-in-test enforcement applied

Evaluation
----------
Keras test accuracy: 0.961080
TFLite test accuracy: 0.961080
Background present in test: True

Important note
--------------
source_type is metadata, not label.
angle_deg is metadata, not label.
distance_m is metadata, not label.
The target label is angle_class.

Generated files
---------------
- best_audio_angle_4ch_rawwave_1dcnn_bgtest.keras
- audio_angle_4ch_rawwave_1dcnn_float32_bgtest.tflite
- angle_labels.json
- preprocess_config.json
- train_history_tflite_keras_40ep_bgtest.csv
- test_predictions_tflite_keras_40ep_bgtest.csv
- confusion_matrix_tflite_keras_bgtest.png
- train_val_accuracy_tflite_keras_bgtest.png
- tflite_inference_test.py
- README_result_summary.txt
- audio_angle_tflite_final_bgtest.zip
