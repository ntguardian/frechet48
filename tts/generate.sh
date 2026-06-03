#!/usr/bin/env bash
#
# Generate the Preface + Introduction audio reading with Kokoro TTS + ffmpeg.
#
#   - Each transcript listed in manifest.txt is rendered to its own clip.
#   - "-head" files (titles)  -> 0.7 speed, followed by 1 s of silence.
#   - "-body" files (prose)   -> 0.8 speed.
#   - All clips are concatenated in manifest order into one .wav in tts/.
#
# Re-run safe: existing clips in audio/ are overwritten. Usage: bash generate.sh

set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TRANSCRIPTS="$HERE/transcripts"
AUDIO="$HERE/audio"
MANIFEST="$HERE/manifest.txt"
OUT="$HERE/frechet48-preface-introduction.wav"

MODEL="$HOME/Development/kokoro-model-files/kokoro-v1.0.onnx"
VOICES="$HOME/Development/kokoro-model-files/voices-v1.0.bin"
VOICE="am_santa"
LANG="en-us"

HEAD_SPEED="0.7"
BODY_SPEED="0.8"
GAP_SECONDS="1"

mkdir -p "$AUDIO"

# A 1-second silence clip matching Kokoro's output format (24 kHz mono, 16-bit).
SILENCE="$AUDIO/_silence-${GAP_SECONDS}s.wav"
ffmpeg -y -f lavfi -i "anullsrc=r=24000:cl=mono" -t "$GAP_SECONDS" -c:a pcm_s16le "$SILENCE" >/dev/null 2>&1

CONCAT_LIST="$AUDIO/_concat.txt"
: > "$CONCAT_LIST"

while IFS= read -r line; do
    # skip blank lines and comments
    [ -z "$line" ] && continue
    case "$line" in \#*) continue ;; esac

    src="$TRANSCRIPTS/$line"
    clip="$AUDIO/${line%.txt}.wav"

    case "$line" in
        *-head.txt) speed="$HEAD_SPEED" ;;
        *)          speed="$BODY_SPEED" ;;
    esac

    echo ">> rendering $line  (speed $speed)"
    kokoro-tts "$src" "$clip" --model "$MODEL" --voices "$VOICES" \
        --voice "$VOICE" --lang "$LANG" --speed "$speed"

    echo "file '$clip'" >> "$CONCAT_LIST"
    # a header is followed by a beat of silence before its body
    case "$line" in
        *-head.txt) echo "file '$SILENCE'" >> "$CONCAT_LIST" ;;
    esac
done < "$MANIFEST"

echo ">> concatenating to $OUT"
ffmpeg -y -f concat -safe 0 -i "$CONCAT_LIST" -c:a pcm_s16le "$OUT" >/dev/null 2>&1

echo ">> done: $OUT"
