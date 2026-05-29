FROM python:3.9-slim



# تحديث النظام وتثبيت FFmpeg و Git

RUN apt-get update && apt-get install -y ffmpeg git && rm -rf /var/lib/apt/lists/*



WORKDIR /app



COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt



COPY app.py .



# تشغيل الخادم

CMD ["python", "app.py"]


