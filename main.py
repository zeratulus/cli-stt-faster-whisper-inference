from faster_whisper import WhisperModel
import os
import argparse
import torch
from utils import is_audio_file, extract_filename, get_audio_files_recursive

DIR_CURRENT = os.getcwd()

args = argparse.ArgumentParser()
args.add_argument('--dir', type=str, dest='dir', required=True, help='Path to directory to process with audio files')
args.add_argument('--model', type=str, dest='model', default='large-v3', help='Whisper model to use for inference')
args.add_argument('--beams', type=int, dest='beams', default=5, help='Whisper model beam_size parameter')
args.add_argument('--use_vad', type=bool, dest='is_vad', default=True, help='Whisper Silero VAD usage')
args = args.parse_args()

if not os.path.isdir(args.dir):
    raise NotADirectoryError(args.dir)

DIR_OUTPUTS = DIR_CURRENT + '/outputs/'
if not os.path.isdir(DIR_OUTPUTS):
    os.mkdir(DIR_OUTPUTS)

MODEL_FAMILY = args.model
device = 'cuda' if torch.cuda.is_available() else 'cpu'
model = WhisperModel(MODEL_FAMILY, device=device, compute_type="float16")

files_to_process = get_audio_files_recursive(args.dir)
if len(files_to_process) == 0:
    raise FileNotFoundError(f"No allowed audio files found in {args.dir}")

for file in files_to_process:
    if is_audio_file(file):
        current_filename = extract_filename(file)
        segments, info = model.transcribe(file, beam_size=args.beams, vad_filter=args.is_vad)

        print("Detected language '%s' with probability %f" % (info.language, info.language_probability))

        results = ''
        for i, segment in enumerate(segments):
            text = segment.text
            results += text + ' '
            print("[%.2fs -> %.2fs] %s" % (segment.start, segment.end, text))

        with open(os.path.join(DIR_OUTPUTS, f"{current_filename}.txt"), 'w') as f:
            f.write(results)
    else:
        print(f"Skipping {file} as it is not an allowed audio file")