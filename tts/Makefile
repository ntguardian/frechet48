# Makefile -- spoken-audio reading of Frechet (1948) via Kokoro TTS + ffmpeg.
#
# Targets:
#   make            (= make all)  build frechet48.mp3 from the transcripts
#   make frechet48.wav            stitch all clips, no MP3 encode
#   make clean                    remove all generated WAV/MP3 + concat list
#
# Each transcript in transcripts/ becomes one clip in audio/:
#   *-head.txt  -> rendered at HEAD_SPEED, bracketed by GAP s of silence
#   *-body.txt  -> rendered at BODY_SPEED
# Clips are stitched in the order given by manifest.txt (blank lines and
# lines beginning with # are ignored).
#
# A clip is re-rendered only when its transcript is newer -- ordinary Make
# behaviour, so editing one transcript re-renders just that clip.
# NOTE: changing VOICE or a speed does NOT invalidate existing clips; run
#   make clean && make
# to re-render the whole paper in a new voice.

# Anchor every path to this Makefile's own directory, so it works from anywhere
# (e.g. `make -C tts` or `make -f tts/Makefile`).
HERE := $(patsubst %/,%,$(dir $(abspath $(lastword $(MAKEFILE_LIST)))))

MODEL       ?= $(HOME)/Development/kokoro-model-files/kokoro-v1.0.onnx
VOICES      ?= $(HOME)/Development/kokoro-model-files/voices-v1.0.bin
VOICE       ?= bm_lewis
TTS_LANG    ?= en-us
HEAD_SPEED  ?= 0.7
BODY_SPEED  ?= 0.8
GAP         ?= 1
MP3_BITRATE ?= 96k

# kokoro-tts invocation shared by the head/body rules ($< transcript, $@ clip).
KOKORO = kokoro-tts "$<" "$@" --model "$(MODEL)" --voices "$(VOICES)" \
         --voice "$(VOICE)" --lang "$(TTS_LANG)"

# Reading order + clip list, derived from the manifest.
ORDER   := $(shell awk 'NF && $$1 !~ /^#/ {print $$1}' $(HERE)/manifest.txt)
CLIPS   := $(patsubst %.txt,$(HERE)/audio/%.wav,$(ORDER))
SILENCE := $(HERE)/audio/_silence.wav
CONCAT  := $(HERE)/audio/_concat.txt

.PHONY: all clean
.DELETE_ON_ERROR:

all: $(HERE)/frechet48.mp3

# --- per-clip synthesis: titles at 0.7, bodies at 0.8 ------------------------
$(HERE)/audio/%-head.wav: $(HERE)/transcripts/%-head.txt | $(HERE)/audio
	@echo ">> rendering $* (head)"
	$(KOKORO) --speed $(HEAD_SPEED)

$(HERE)/audio/%-body.wav: $(HERE)/transcripts/%-body.txt | $(HERE)/audio
	@echo ">> rendering $* (body)"
	$(KOKORO) --speed $(BODY_SPEED)

# --- one second of silence (24 kHz mono, matching Kokoro output) -------------
$(SILENCE): | $(HERE)/audio
	ffmpeg -y -f lavfi -i "anullsrc=r=24000:cl=mono" -t $(GAP) -c:a pcm_s16le "$@" >/dev/null 2>&1

$(HERE)/audio:
	mkdir -p "$@"

# --- stitch in manifest order; each title padded with silence before & after -
$(HERE)/frechet48.wav: $(CLIPS) $(SILENCE) $(HERE)/manifest.txt
	@echo ">> assembling $@"
	@: > "$(CONCAT)"
	@while read -r f; do \
		case "$$f" in ''|\#*) continue ;; esac; \
		clip="$(HERE)/audio/$${f%.txt}.wav"; \
		case "$$f" in \
			*-head.txt) printf "file '%s'\nfile '%s'\nfile '%s'\n" "$(SILENCE)" "$$clip" "$(SILENCE)" >> "$(CONCAT)" ;; \
			*)          printf "file '%s'\n" "$$clip" >> "$(CONCAT)" ;; \
		esac; \
	done < "$(HERE)/manifest.txt"
	ffmpeg -y -f concat -safe 0 -i "$(CONCAT)" -c:a pcm_s16le "$@" >/dev/null 2>&1

# --- encode the final MP3 ----------------------------------------------------
$(HERE)/frechet48.mp3: $(HERE)/frechet48.wav
	@echo ">> encoding $@"
	ffmpeg -y -i "$<" -c:a libmp3lame -b:a $(MP3_BITRATE) "$@" >/dev/null 2>&1

# --- remove all generated audio ----------------------------------------------
clean:
	rm -f $(HERE)/audio/*.wav $(HERE)/audio/*.mp3 $(CONCAT) $(HERE)/*.wav $(HERE)/*.mp3
