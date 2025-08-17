# CLI tool for STT (ASR) from directory with audio files with Faster Whisper

[![Stand With Ukraine](https://raw.githubusercontent.com/vshymanskyy/StandWithUkraine/main/banner2-direct.svg)](https://vshymanskyy.github.io/StandWithUkraine/)

**Installation:**
>pip install -r requirements.txt

If you want to try this code with CUDA enabled, install torch with following command:
> pip install torch torchvision --index-url https://download.pytorch.org/whl/cu129

Or use this page for getting of latest or specified version of torch:  
> https://pytorch.org/get-started/locally/

**How to use:**
> python main.py --dir "/home/ailus/Projects/RD-GenAI-Course/GenAi-Course/Lecture-13-TTS-STT/homework-stt/samples"

- Currently process only WAV and MP3 files

Available CLI arguments you can see with:
> python main.py --help

PS. Take in your mind that all samples in samples directory was generated with TTS script from this repo:
> https://github.com/zeratulus/cli-tts-styletts2-ukrainian

Also provided samples.csv prepared from CSV file from TTS script and that's all synthetic...

Have a nice day and Good Luck!
With best regards Serhii Herenko.