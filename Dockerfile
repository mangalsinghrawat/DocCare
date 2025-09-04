# Use a small official Python image
FROM python:3.11-slim

# Prevents Python from creating .pyc files and enables unbuffered logs
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Working directory inside the container
WORKDIR /app

# System deps (only if you need them; commented-out by default)
# RUN apt-get update && apt-get install -y --no-install-recommends \
#     build-essential default-libmysqlclient-dev gcc && \
#     rm -rf /var/lib/apt/lists/*

# Install Python deps first (better caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your app
COPY . .

# Expose the port FastAPI will run on
EXPOSE 8000

# Use env var PORT if provided, else 8000
ENV PORT=8000

# Start the server
# If your app is in app/main.py and the FastAPI instance is named `app`, leave as is.
# Otherwise change to "package.module:app"
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT}"]
