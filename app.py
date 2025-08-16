from flask import Flask, render_template, request, jsonify
from googletrans import Translator
from gtts import gTTS
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/translate', methods=['POST'])
def translate():
    data = request.json
    text = data.get('text', '')
    target_lang = data.get('language', 'hi')  # default Hindi

    try:
        # Translate text
        translator = Translator()
        translated = translator.translate(text, dest=target_lang)
        translated_text = translated.text

        # Convert translated text to speech
        tts = gTTS(translated_text, lang=target_lang)
        tts_file = "static/translated_audio.mp3"
        tts.save(tts_file)

        return jsonify({
            "translated_text": translated_text,
            "audio_url": tts_file
        })

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(debug=True)
