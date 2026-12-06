import argparse
import math
import re
import subprocess
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Gain-only peak adjustment for vocal recording.")
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--peak", type=float, default=-6.0)
    args = parser.parse_args()
    if not args.input.is_file() or args.output.exists() or args.output.suffix.lower() != ".wav" or args.input.resolve() == args.output.resolve():
        parser.error("Use an existing input and a new, distinct WAV output.")
    if not math.isfinite(args.peak) or not -24 <= args.peak <= -1:
        parser.error("Peak target must be between -24 and -1 dBFS.")
    scan = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(args.input), "-map", "0:a:0", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True, check=True)
    match = re.search(r"max_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", scan.stderr)
    if not match:
        raise RuntimeError("Could not measure peak.")
    measured = float(match.group(1))
    if measured <= -90:
        raise RuntimeError("Audio is silent or too quiet.")
    gain = min(0.0, args.peak - measured)
    subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-n", "-i", str(args.input), "-map", "0:a:0", "-af", f"volume={gain:.2f}dB", "-c:a", "pcm_s24le", str(args.output)], check=True)
    print(f"Applied {gain:.2f} dB attenuation; source preserved.")

if __name__ == "__main__":
    main()
