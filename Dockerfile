FROM python:3.13-alpine

ENV PORT 80
ENV APP_HOME=/home/myapp
WORKDIR ${APP_HOME}

RUN mkdir -p ${APP_HOME} \
    && chown -R nobody:nobody ${APP_HOME}

ENV HOME ${APP_HOME}
ENV PATH ${APP_HOME}/.local/bin:${PATH}

USER nobody

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt --user

ARG WHEEL_FILE

COPY dist/${WHEEL_FILE} ./${WHEEL_FILE}
RUN pip install -q ./${WHEEL_FILE} --user \
    && rm ./${WHEEL_FILE}

CMD exec gunicorn --bind :${PORT} --workers 1 --threads 8 \
    'myapp:create_app()'
