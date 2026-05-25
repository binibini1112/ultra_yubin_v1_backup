import json
import numpy as np
import soundfile as sf
import scipy.signal

try:
    import tflite_runtime.interpreter as tflite
except Exception:
    import tensorflow.lite as tflite


TARGET_SR = 16000
CLIP_SAMPLES = 16000


def load_wav_4ch(path, target_sr=16000):
    x, sr = sf.read(str(path), dtype="float32", always_2d=True)

    ch = x.shape[1]

    if ch == 6:
        x = x[:, [1, 2, 3, 4]]
    elif ch == 4:
        x = x
    elif ch > 4:
        x = x[:, :4]
    else:
        raise ValueError(f"channel count < 4, got {ch}")

    if sr != target_sr:
        gcd = np.gcd(sr, target_sr)
        up = target_sr // gcd
        down = sr // gcd
        x = scipy.signal.resample_poly(x, up, down, axis=0).astype(np.float32)

    return x.astype(np.float32)


def normalize_segment_per_channel(x):
    mean = x.mean(axis=0, keepdims=True)
    std = x.std(axis=0, keepdims=True)
    return ((x - mean) / (std + 1e-6)).astype(np.float32)


def predict_tflite(model_path, wav_path, start_sec=0.0):
    wav = load_wav_4ch(wav_path, TARGET_SR)

    start_sample = int(round(start_sec * TARGET_SR))
    seg = wav[start_sample:start_sample + CLIP_SAMPLES, :]

    if seg.shape[0] < CLIP_SAMPLES:
        pad_len = CLIP_SAMPLES - seg.shape[0]
        seg = np.pad(seg, ((0, pad_len), (0, 0)), mode="constant")
    elif seg.shape[0] > CLIP_SAMPLES:
        seg = seg[:CLIP_SAMPLES, :]

    seg = normalize_segment_per_channel(seg)

    x = seg[None, :, :].astype(np.float32)  # [1, 16000, 4]

    interpreter = tflite.Interpreter(model_path=str(model_path))
    interpreter.allocate_tensors()

    input_details = interpreter.get_input_details()
    output_details = interpreter.get_output_details()

    interpreter.set_tensor(input_details[0]["index"], x)
    interpreter.invoke()

    probs = interpreter.get_tensor(output_details[0]["index"])[0]
    pred_class = int(np.argmax(probs))
    angle_deg = [0, 60, 120, 180, 240, 300][pred_class]

    return {
        "pred_class": pred_class,
        "angle_deg": angle_deg,
        "probs": probs.tolist(),
    }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True, help="Path to .tflite model")
    parser.add_argument("--wav", required=True, help="Path to WAV file")
    parser.add_argument("--start_sec", type=float, default=0.0)
    args = parser.parse_args()

    result = predict_tflite(args.model, args.wav, args.start_sec)
    print(json.dumps(result, indent=2))
