import csv
import json
import os

from collections import namedtuple
from typing import Dict, List

# APP_HOME = '/home/markov/projects/flask-myapp/myapp'
APP_HOME = (
    '/home/myapp/.local/lib/python3.13/site-packages/myapp'
)
COUNTRY_LISTS_FILE = os.path.join(APP_HOME, 'country_lists.csv')
RANK_BY_YEAR_FILE = os.path.join(APP_HOME, 'rank_by_year.csv')


CountryRecord = namedtuple('CountryRecord', 'code name region')


def extract_only_codes(pairs: List[tuple]) -> List[str]:
    return pairs[0][1]


def get_visa_free_countries(
    csvreader: csv.DictReader,
) -> Dict[str, List[str]]:
    """Builds a dictionary mapping a passport (represented with
    country name) to a list of visa-free countries (represented
    with country codes) it can access
    """
    visa_free_countries = {}
    for row in csvreader:
        country = row['country']
        visa_on_arrival = json.loads(
            row['visa_on_arrival'],
            object_pairs_hook=extract_only_codes,
        )
        visa_free_access = json.loads(
            row['visa_free_access'],
            object_pairs_hook=extract_only_codes,
        )
        eauth = json.loads(
            row['electronic_travel_authorisation'],
            object_pairs_hook=extract_only_codes,
        )
        visa_free_countries[country] = (
            visa_on_arrival[0] + visa_free_access[0] + eauth[0]
        )

    return visa_free_countries


def get_country_records(
    csvreader: csv.DictReader,
) -> Dict[str, CountryRecord]:
    """Builds a dictionary mapping country code to
    a CountryRecord namedtuple
    """
    country_records = {}
    for row in csvreader:
        code = row['code']
        country_name = row['country']
        region = row['region']
        if code not in country_records:
            country_records[code] = CountryRecord(
                code=code, name=country_name, region=region
            )

    return country_records


with open(
    RANK_BY_YEAR_FILE, newline='', encoding='utf-8'
) as csvfile:
    reader = csv.DictReader(csvfile)
    COUNTRY_RECORDS = get_country_records(reader)

# Create a list of country names sorted alphabetically
country_names = [
    country_rec.name for country_rec in COUNTRY_RECORDS.values()
]
SORTED_COUNTRY_NAMES = sorted(country_names)


# Create a dictionary containing a list of visa free countries
# VISA_FREE_COUNTRIES['Italy'] should return ['ES', 'DE', ....]
with open(
    COUNTRY_LISTS_FILE, newline='', encoding='utf-8'
) as csvfile:
    reader = csv.DictReader(csvfile)
    VISA_FREE_COUNTRIES = get_visa_free_countries(reader)
