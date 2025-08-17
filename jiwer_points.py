import jiwer.measures as jiwer
import pandas as pd
import argparse
import os

""" Works only with numeric file names according to CSV file line numbers.

Was written as homework for Gen AI course, to check TTS generated and STT transcribed data.

How to use:
python jiwer_points.py --dir "/home/ailus/Projects/RD-GenAI-Course/GenAi-Course/Lecture-13-TTS-STT/homework-stt/outputs" --csv "/home/ailus/Projects/RD-GenAI-Course/GenAi-Course/Lecture-13-TTS-STT/homework-stt/samples/samples.csv"

"""
args = argparse.ArgumentParser()
args.add_argument('--dir', type=str, dest='dir', required=True, help='Path to directory to process with transcribed files')
args.add_argument('--csv', type=str, dest='csv', required=True, help='CSV file to jiwer process must contain prepared transcription of transcribed files')
args = args.parse_args()

if not os.path.isdir(args.dir):
    raise NotADirectoryError(args.dir)

if not os.path.isfile(args.csv):
    raise FileNotFoundError(args.csv)

df = pd.read_csv(args.csv)

for index, row in df.iterrows():
    current_file = os.path.join(args.dir, f"{index}.txt")
    if os.path.isfile(current_file):
        with open(current_file, 'r') as f:
            reference = f.read()

        hypothesis = row['hypothesis']
        wer_point = jiwer.wer(reference, hypothesis)
        cer_point = jiwer.cer(reference, hypothesis)
        mer_point = jiwer.mer(reference, hypothesis)
        wip_point = jiwer.wip(reference, hypothesis)
        wil_point = jiwer.wil(reference, hypothesis)

        print(f"Scores for {current_file} is:")
        print(f" > WER: {wer_point}, CER: {cer_point}, MER: {mer_point}, WIP: {wip_point}, WIL: {wil_point}")
    else:
        print(f"File {current_file} not found.")