
import os
import numpy as np
import music21
import tensorflow as tf
from tensorflow.keras import layers, models

# Step 1: Load MIDI files
midi_folder = "data/midi"
notes = []

print("Loading MIDI files...")

for file in os.listdir(midi_folder):
    if file.endswith(".mid"):
        try:
            score = music21.converter.parse(
                os.path.join(midi_folder, file)
            )

            for element in score.flatten().notes:
                if isinstance(element, music21.note.Note):
                    notes.append(str(element.pitch))

                elif isinstance(element, music21.chord.Chord):
                    notes.append(".".join(
                        str(n) for n in element.normalOrder
                    ))

        except Exception as e:
            print("Skipping", file, e)

print("Total notes collected:", len(notes))

# Step 2: Prepare training sequences
if len(notes) < 101:
    raise ValueError("Not enough notes to train the model.")

sequence_length = 100
unique_notes = sorted(set(notes))

note_to_int = {
    note: number for number, note in enumerate(unique_notes)
}

network_input = []
network_output = []

for i in range(len(notes) - sequence_length):
    sequence = notes[i:i + sequence_length]

    network_input.append([
        note_to_int[note] for note in sequence
    ])

    network_output.append(
        note_to_int[notes[i + sequence_length]]
    )

X = np.array(network_input)
y = np.array(network_output)

# Step 3: Normalize input
X = X / float(len(unique_notes))

# Step 4: Build LSTM model
model = models.Sequential([
    layers.Input(shape=(sequence_length,)),
    layers.Embedding(len(unique_notes), 128),
    layers.LSTM(256, return_sequences=True),
    layers.Dropout(0.3),
    layers.LSTM(256),
    layers.Dropout(0.3),
    layers.Dense(len(unique_notes), activation="softmax")
])

model.compile(
    loss="sparse_categorical_crossentropy",
    optimizer="adam"
)

# Step 5: Train model
print("Starting LSTM training...")

model.fit(
    X,
    y,
    epochs=20,
    batch_size=64
)

# Step 6: Save model
model.save("music_model.keras")

np.save("unique_notes.npy", np.array(unique_notes))

print("Training completed successfully!")
print("Model saved as music_model.keras")
