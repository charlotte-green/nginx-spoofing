FROM python:3.14-slim-bookworm

WORKDIR /app

RUN pip install flask gunicorn

COPY src /app

EXPOSE 5000

CMD ["gunicorn", "-b", "0.0.0.0:5000", "--access-logfile", "-", "--error-logfile", "-", "app:app"]
