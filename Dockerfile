FROM python:3.10-slim
EXPOSE 5000
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
COPY requirements.txt .
RUN python -m pip install -r requirements.txt
WORKDIR /app
COPY . /app

# Install system dependencies for libmagic
RUN apt-get update && apt-get install -y libmagic-dev

# Create the non-root user BEFORE using it in chown
RUN adduser -u 5678 --disabled-password --gecos "" appuser && chown -R appuser /app

# Create the profile subdirectory and ensure appuser has write permissions
RUN mkdir -p /app/app/static/images/profile
RUN chown -R appuser /app/app/static/images/profile

USER appuser
CMD ["gunicorn", "app.__init__:create_app()", "-b", "0.0.0.0:5008"]