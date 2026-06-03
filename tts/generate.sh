#!/usr/bin/env bash
#
# Generate the Preface + Introduction audio reading with Kokoro TTS + ffmpeg.
#
#   - Each transcript listed in manifest.txt is rendered to its own clip.
#   - "-head" files (titles)  -> 0.7 speed, with 1 s of silence before AND after.
#   - "-body" files (prose)   -> 0.8 speed.
#   - All clips are concatenated in manifest order into one .wav (and .mp3) in tts/.
#
# Re-run safe: a clip is re-rendered only if missing or older than its
# transcript, so changing only the assembly is fast. Usage: bash generate.sh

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

    if [ -f "$clip" ] && [ "$clip" -nt "$src" ]; then
        echo ">> skipping $line (clip up to date)"
    else
        echo ">> rendering $line  (speed $speed)"
        kokoro-tts "$src" "$clip" --model "$MODEL" --voices "$VOICES" \
            --voice "$VOICE" --lang "$LANG" --speed "$speed"
    fi

    # a section title gets a beat of silence both before and after it
    case "$line" in
        *-head.txt)
            echo "file '$SILENCE'" >> "$CONCAT_LIST"
            echo "file '$clip'"    >> "$CONCAT_LIST"
            echo "file '$SILENCE'" >> "$CONCAT_LIST"
            ;;
        *)
            echo "file '$clip'"    >> "$CONCAT_LIST"
            ;;
    esac
done < "$MANIFEST"

echo ">> concatenating to $OUT"
ffmpeg -y -f concat -safe 0 -i "$CONCAT_LIST" -c:a pcm_s16le "$OUT" >/dev/null 2>&1

OUT_MP3="${OUT%.wav}.mp3"
echo ">> encoding $OUT_MP3"
ffmpeg -y -i "$OUT" -c:a libmp3lame -b:a 96k "$OUT_MP3" >/dev/null 2>&1

echo ">> done: $OUT"
echo ">> done: $OUT_MP3"
