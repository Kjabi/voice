import os
import zipfile
import random
from gtts import gTTS
from pydub import AudioSegment


# =========================
# Directory setup
# =========================

os.makedirs("dataset/reading", exist_ok=True)
os.makedirs("dataset/memorising", exist_ok=True)
os.makedirs("dataset/understanding", exist_ok=True)

# =========================
# TEXT DEFINITIONS
# =========================

# 1. Reading (formal, complete)
reading_text = (
    "Water treatment is the process of removing physical, chemical, and biological "
    "impurities from water to make it safe for drinking and other uses. It involves "
    "several stages such as screening to remove large particles, coagulation and "
    "flocculation to clump fine impurities, sedimentation to allow heavy particles "
    "to settle, filtration to remove remaining suspended matter, and disinfection "
    "to kill harmful microorganisms. Common disinfection methods include chlorination, "
    "ultraviolet treatment, and ozonation. Water treatment is essential for preventing "
    "water-borne diseases and ensuring a reliable supply of safe water."
)

# 2. Memorising (slow, hesitant, incomplete)
memorising_text = (
    "Water treatment is... um... the process of removing... physical and chemical... "
    "impurities from water... to make it safe... for drinking. It has... uh... several "
    "steps like screening... to remove big particles... coagulation and flocculation... "
    "where small impurities join together... sedimentation... filtration... and "
    "disinfection. Common methods are... chlorine... UV treatment... and ozonation. "
    "Water treatment is important... for preventing diseases... and safe water supply."
)

# 3. Understanding (paraphrased explanation)
understanding_text = (
    "Basically, water treatment means cleaning water so that people can use it safely. "
    "First, unwanted dirt and particles are removed from the water. Then smaller "
    "impurities are made to stick together and allowed to settle down. After that, "
    "the water is filtered and treated using chemicals or light to destroy germs. "
    "This whole process helps prevent diseases and makes sure that clean water is "
    "available for homes, industries, and agriculture."
)

# =========================
# AUDIO GENERATION FUNCTION
# =========================

def generate_and_pad_audio(
    text,
    output_path,
    target_length_ms=45000,
    slow=False,
    lang="en",
    tld="com"
):
    tts = gTTS(
        text=text,
        lang=lang,
        slow=slow,
        tld=tld
    )

    temp_mp3 = "temp_audio.mp3"
    tts.save(temp_mp3)

    audio = AudioSegment.from_mp3(temp_mp3)
    current_length = len(audio)

    # Pad or trim to exactly 45 seconds
    if current_length < target_length_ms:
        audio += AudioSegment.silent(duration=target_length_ms - current_length)
    else:
        audio = audio[:target_length_ms]

    audio.export(output_path, format="wav")
    os.remove(temp_mp3)

# =========================
# DATASET GENERATION
# =========================

accents = ['com', 'co.uk', 'ca', 'co.in', 'com.au']


print("Generating READING samples...")
for i in range(1, 87):
    generate_and_pad_audio(
        reading_text,
        f"dataset/reading/r_{i}.wav",
        slow=False,
        tld=random.choice(accents)
    )


print("Generating MEMORISING samples...")
for i in range(1, 39):
    generate_and_pad_audio(
        memorising_text,
        f"dataset/memorising/m_{i}.wav",
        slow=True,
        tld=random.choice(accents)
    )


print("Generating UNDERSTANDING samples...")


for i in range(1, 20):
    generate_and_pad_audio(
        understanding_text,
        f"dataset/understanding/u_{i}.wav",
        slow=False,
        tld=random.choice(accents)
    )

# =========================
# ZIP THE DATASET
# =========================

zip_filename = "water_treatment_speech_dataset.zip"
with zipfile.ZipFile(zip_filename, "w", zipfile.ZIP_DEFLATED) as zipf:
    for root, _, files in os.walk("dataset"):
        for file in files:
            full_path = os.path.join(root, file)
            zipf.write(full_path, arcname=full_path)


print("===================================")
print("Dataset generation completed.")
print(f"ZIP file created at:\n{os.path.abspath(zip_filename)}")
print("===================================")


