FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY einai/ ./einai/

EXPOSE 8000
CMD ["uvicorn", "einai.server:app", "--host", "0.0.0.0", "--port", "8000"]
