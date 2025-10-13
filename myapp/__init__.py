import csv
import os

from collections import defaultdict, namedtuple
from logging.config import dictConfig
from typing import Dict, List

from werkzeug.middleware.proxy_fix import ProxyFix
from flask import Flask, render_template, request

from .data_loader import (
    COUNTRY_RECORDS,
    SORTED_COUNTRY_NAMES,
    VISA_FREE_COUNTRIES,
)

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


def convert(pairs):
    return CountryRecord(code=pairs[0][1], name=pairs[1][1])

def only_names(pairs):
    return pairs[1][1]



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


    @app.get('/')
    def get_passports():
        query = request.args.get('query')
        all_countries = SORTED_COUNTRY_NAMES
        search_results = []

        if query:
            normalized_query = query.lower().strip()
            search_results = [
                country_name
                for country_name in all_countries
                if country_name.lower().startswith(
                        normalized_query
                )
            ]

        return render_template(
            'index.html',
            search_query=query,
            search_results=search_results,
            passports=all_countries
        )


    @app.get('/countries/visa_free')
    def visa_free():
        passport = request.args.get('passport')
        countries_codes = VISA_FREE_COUNTRIES.get(passport, [])

        countries_by_region = defaultdict(list)
        for country_code in countries_codes:
            country_rec = COUNTRY_RECORDS.get(country_code)
            if country_rec:
                countries_by_region[country_rec.region].append(
                    country_rec.name
                )

        sorted_dict = dict(sorted(
            countries_by_region.items(), key=lambda item: item[0]
        ))

        return render_template(
            'visa_free.html',
            passport=passport,
            destinations_number=len(countries_codes),
            countries=sorted_dict,
        )

    return app
