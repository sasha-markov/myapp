# syntax=docker/dockerfile:1.2

FROM python:3.13-alpine


ENV APP_HOME=/home/myapp
WORKDIR ${APP_HOME}

RUN mkdir -p ${APP_HOME} \
    && chown -R nobody:nobody ${APP_HOME}

ENV HOME ${APP_HOME}
ENV PATH ${APP_HOME}/.local/bin:${PATH}

USER nobody
COPY --chown=nobody:nobody *.csv ./

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt --user

ARG WHEEL_FILE

COPY dist/${WHEEL_FILE} ./${WHEEL_FILE}
RUN pip install -q ./${WHEEL_FILE} --user \
    && rm ./${WHEEL_FILE}

ENV MYAPP_LOG ${APP_HOME}/myapp.log
ENV PYTHONOPTIMIZE 2


CMD exec gunicorn --bind :${PORT} -w 1 'myapp:create_app()'
