import os
from logging.config import dictConfig

from werkzeug.middleware.proxy_fix import ProxyFix
from flask import Flask, render_template, request


myapp_log = os.environ.get(
    'MYAPP_LOG', '/var/log/myapp/myapp.log'
)
log_level = os.environ.get('MYAPP_LOG_LEVEL', 'INFO')

myappConfig = {
    'version': 1,
    'formatters': {
        'default': {
            'format': '[%(asctime)s] %(levelname)s in %(module)s: %(message)s',
            'style': '%',
        }
    },
    'handlers': {
        'wsgi': {
            'class': 'logging.StreamHandler',
            'stream': 'ext://flask.logging.wsgi_errors_stream',
            'formatter': 'default',
        },
        'file': {
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': myapp_log,
            'maxBytes': 1_000_000,
            'backupCount': 5,
            'formatter': 'default',
        },
    },
    'root': {'level': log_level, 'handlers': ['wsgi', 'file']},
}


def create_app(test_config=None):
    # create logging configuration
    dictConfig(myappConfig)
    # create and configure the app
    app = Flask(__name__, instance_relative_config=True)

    if test_config is None:
        app.wsgi_app = ProxyFix(
            app.wsgi_app,
            x_for=1,
            x_proto=1,
            x_host=1,
            x_prefix=1,
        )
        app.config.from_pyfile('config.py', silent=False)
    else:
        app.config.from_mapping(test_config)

    # from . import mymodule
    # app.register_blueprint(mymodule.bp)

    # @app.route('/', methods=['GET', 'POST'])
    # def hello():
    #     context = None
    #     return render_template('index.html', context=context)

    @app.get('/passports')
    def passports():
        query = request.args.get('query')
        print(query)
        return render_template('index.html', context=query)


    @app.get('/countries')
    def visa_free():
        passport = request.args.get('passport')
        countries = {
            'South America': ['Argentina', 'Brazil']
        }
        return render_template(
            'visa_free.html', countries=countries
        )

    return app
