import whisper

model = whisper.load_model("base")

audio_path = './flatline - 5sos (slowed + reverb).mp3'

result = model.transcribe(audio_path)
transcribed_text = result["text"]

with open('./transcribe.txt', "r") as f:
    f.write(transcribed_text)



