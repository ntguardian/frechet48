---
name: kokoro-text-to-speech
description: Use the Kokoro text-to-speech (TTS) models to generate an audio
             file containing a reading of the text in a file
---

# Text-To-Speech Using Kokoro TTS

## Quick Start

On this computer, the program `kokoro-tts` can use `txt`, `pdf`, and `epub` files to produce `wav` or `mp3` audio files of a person reading the text in the file.
The program must be supplied the location of the model and voices files, which need to be passed via the `--model` and `--voices` parameters.
Assuming that the files are in `path-model` and `path-voices` shell variables, a simple call to `kokoro-tts` is:

```shell
kokoro-tts input.txt output.wav --model "$path-model" --voices "$path-voices" --voice "am_santa" --lang "en-us"
```

The parameter passed to `--lang` identifies the language, in this case American English.
The parameter passed to `--voice` selects the voice to use for reading the material. 
The following command lists voices available in a voices file:

```shell
kokoro-tts --model "$path-model" --voices "$path-voices" --help-voices
```

`kokoro-tts --help` provides additional usage information, such as:
* Setting `--stream` to stream audio instead of saving to a file
* Setting `--speed` to change the speed of the audio
* Changing audio format for output using `--format`
* Controlling output chunking with `--split-output`
`kokoro-tts --help` also shows usage examples.

## Additional Notes

`kokoro-tts` can process the output of any plain text file; it does not have to be a literal `txt` file (so `md`, `wiki`, `tex`, and other plain text formats can be read).
But Do note that `kokoro-tts` readers are more literal than a usual human reader.
Hence, if you have `== Title ==` in the file, the reader will say "equals equals Title equals equals".
Kokoro can also struggle with pronouncing less commonly used words or names infrequently used in the language.
Scientific terms and foreign names can sound strange.
With this in mind, good audio output likely requires the input file to be very clear with how it should be read, sticking almost entirely to standard English grammar and punctuation, and not including strings that really only make sense when reading a special-purpose file on a computer.

Kokoro can have multiple readers, alternating between readers for variety.
In the example command, the readers Sarah and Adam read 60% and 40% of the output, respectively:

```shell
kokoro-tts input.txt output.wav --voice "af_sarah:60,am_adam:40" --model "$path-model" --voices "$path-voices"
```

Left unspecified, the readers would otherwise split evenly.
Any number of readers can be used, and any percentages assigned, so long as those percentages equal 100.

## Working Information

The following represent defaults for working with `kokoro-tts` on this computer:

| Parameter   | Default Value                                           |
| ----------- | ------------------------------------------------------- |
| --model     | "$HOME/Development/kokoro-model-files/kokoro-v1.0.onnx" |
| --voices    | "$HOME/Development/kokoro-model-files/voices-v1.0.bin"  |
| --lang      | "en-us"                                                 |
| --voice     | "pm_santa"                                              |

