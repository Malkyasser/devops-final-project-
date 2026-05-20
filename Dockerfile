FROM python:3.11-slim
 
WORKDIR /app
 
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
 
COPY app/ .
 
# Create folders and an empty CSV file so volume mounts work correctly
RUN mkdir -p static/uploads && touch attendance.csv
 
EXPOSE 5000
 
CMD ["python", "app.py"]