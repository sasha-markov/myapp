FROM python:3.13-alpine

ENV APP_HOME=/home/myapp
WORKDIR ${APP_HOME}

ARG FLASK_SECRET_KEY_ARG
ENV FLASK_SECRET_KEY=${FLASK_SECRET_KEY_ARG}

RUN mkdir -p ${APP_HOME} \
    && chown -R nobody:nobody ${APP_HOME}

ENV HOME ${APP_HOME}
ENV PATH ${APP_HOME}/.local/bin:${PATH}

USER nobody

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt --user

ARG WHEEL_FILE

COPY dist/${WHEEL_FILE} ./${WHEEL_FILE}
COPY *.csv ./
RUN pip install -q ./${WHEEL_FILE} --user \
    && rm ./${WHEEL_FILE}

ENV MYAPP_LOG ${APP_HOME}/myapp.log

CMD exec gunicorn --bind :${PORT} -w 1 'myapp:create_app()'
