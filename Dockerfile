FROM python:3.10

RUN mkdir /app

COPY requirements.txt /app/

COPY ./ /app/

RUN python -m pip install -r /app/requirements.txt

WORKDIR /app

CMD ["source", "venv/bin/activate"]

ENTRYPOINT ["python3", "main.py"]
