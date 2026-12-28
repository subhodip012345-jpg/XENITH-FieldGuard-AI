FROM python:3.12-slim
WORKDIR /srv
COPY . .
RUN pip install --no-cache-dir -r backend/requirements.txt
ENV HOST=0.0.0.0
EXPOSE 8000
CMD ["python","backend/app/main.py"]
