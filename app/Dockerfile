FROM python:3.11-slim
workdir /app
copy /root/app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
copy -r /root/app/* .

EXPOSE 8081
CMD ["python", "-m", "app.src.main"]

