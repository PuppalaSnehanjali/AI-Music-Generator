
import numpy as np
import music21
import tensorflow as tf
import random

# Step 1: Load trained model
model = tf.keras.models.load_model("music_model.keras")

# Step 2: Load unique notes
unique_notes = np.load("unique_notes.npy")

note_to_int = {
    note: number for number, note in enumerate(unique_notes)
}

int_to_note = {
    number: note for number, note in enumerate(unique_notes)
}

# Step 3: Generate music
sequence_length = 100

start = random.randint(
    0,
    len(unique_notes) - 1
)

pattern = [start] * sequence_length

output_notes = []

print("Generating music...")

for _ in range(200):
    prediction_input = np.array(pattern).reshape(1, -1)

    prediction = model.predict(
        prediction_input,
        verbose=0
    )

    index = np.argmax(prediction)

    result = int_to_note[index]

    output_notes.append(result)

    pattern.append(index)
    pattern = pattern[1:]

# Step 4: Convert notes into MIDI
midi_stream = music21.stream.Stream()

for note in output_notes:
    try:
        if "." in note:
            notes_in_chord = note.split(".")
            chord_notes = [
                music21.note.Note(int(n))
                for n in notes_in_chord
            ]

            new_chord = music21.chord.Chord(chord_notes)
            midi_stream.append(new_chord)

        else:
            new_note = music21.note.Note(note)
            midi_stream.append(new_note)

    except Exception:
        pass

# Step 5: Save generated music
midi_stream.write(
    "midi",
    fp="generated_music.mid"
)

print("Music generated successfully!")
print("Saved as generated_music.mid")
