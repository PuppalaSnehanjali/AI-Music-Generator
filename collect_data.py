
import os
from music21 import corpus

# Create MIDI dataset folder
output_folder = "data/midi"
os.makedirs(output_folder, exist_ok=True)

# Collect Bach music from music21 corpus
bach_files = corpus.getComposer("bach")

print("Available Bach music files:", len(bach_files))

count = 0

for file in bach_files:
    if count >= 20:
        break

    try:
        score = corpus.parse(file)

        filename = os.path.basename(str(file))
        filename = os.path.splitext(filename)[0] + ".mid"

        output_path = os.path.join(output_folder, filename)

        score.write("midi", fp=output_path)

        count += 1
        print("Collected:", filename)

    except Exception as error:
        print("Skipping file:", error)

print("MIDI collection completed!")
print("Total MIDI files collected:", count)
