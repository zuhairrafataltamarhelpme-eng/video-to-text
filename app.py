from flask import Flask, request, jsonify
from flask_cors import CORS
import yt_dlp
import whisper
import os

app = Flask(__name__)
# تفعيل CORS للسماح للتطبيق بالتواصل مع الخادم
CORS(app)

print("جاري تحميل النموذج...")
model = whisper.load_model("base")

@app.route('/transcribe', methods=['POST'])
def transcribe():
    data = request.json
    url = data.get("video_url")
    
    if not url:
        return jsonify({"error": "الرجاء إرسال رابط فيديو صالح."}), 400

    try:
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': 'audio.%(ext)s',
            'quiet': True
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        # البحث عن الملف الصوتي المحمل
        downloaded_file = [f for f in os.listdir() if f.startswith('audio.')][0]

        # استخراج النص
        result = model.transcribe(downloaded_file)
        
        # حذف الملف لتنظيف المساحة
        os.remove(downloaded_file)

        return jsonify({"text": result["text"]})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
