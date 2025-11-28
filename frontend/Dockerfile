FROM python:3.11-slim
WORKDIR /app
COPY index.html .
# tiny web server that serves index.html and proxies /api/hello -> backend service
RUN pip install --no-cache-dir flask requests
COPY server.py .
EXPOSE 80
CMD ["python", "server.py"]
