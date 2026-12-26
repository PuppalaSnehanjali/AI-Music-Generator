
# AI Music Generator Using LSTM

## Project Description
The AI Music Generator is a Python-based project that uses
Deep Learning and LSTM (Long Short-Term Memory) to generate
new music sequences by learning patterns from MIDI files.

## Objectives
- Collect MIDI music files.
- Process musical notes using Python.
- Train an LSTM deep learning model.
- Generate new music automatically.
- Save generated music in MIDI format.

## Technologies Used
- Python
- TensorFlow
- Keras
- Music21
- NumPy
- LSTM (Deep Learning)

## Project Structure

AI_Music_Generator/
│
├── data/
│   └── midi/
│
├── collect_data.py
├── train.py
├── generate.py
├── requirements.txt
├── music_model.keras
├── unique_notes.npy
└── README.md

## Installation

Install the required libraries:

pip install -r requirements.txt

## How to Run

Step 1: Collect MIDI files

python collect_data.py

Step 2: Train the LSTM model

python train.py

Step 3: Generate new music

python generate.py

## Output
The project generates a new music file named:

generated_music.mid

## Conclusion
This project demonstrates how Artificial Intelligence
and Deep Learning can be used to generate music
automatically using LSTM neural networks.
