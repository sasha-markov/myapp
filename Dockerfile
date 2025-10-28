ARG WHEEL_FILE

FROM python:3.13.9-alpine3.22
WORKDIR /myapp
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY dist/{WHEEL_FILE} /myapp/
RUN pip install /myapp/{WHEEL_FILE}
