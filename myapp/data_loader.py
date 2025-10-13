import csv
import json

from collections import namedtuple
from typing import Dict, List


COUNTRY_LISTS_FILE = (
    '/home/markov/projects/flask-myapp/myapp/country_lists.csv'
)

RANK_BY_YEAR_FILE = (
    '/home/markov/projects/flask-myapp/myapp/rank_by_year.csv'
)


CountryRecord = namedtuple('CountryRecord', 'code name region')


def extract_only_codes(pairs: List[tuple]) -> List[str]:
    # return [pair[1] for pair in pairs if pair[0] == 'code']
    return pairs[0][1]


def build_adj_dict(
        csvreader: csv.DictReader
) -> Dict[str, List[str]]:
    """Builds a dictionary mapping a passport (represented with
    country name) to a list of visa-free countries (represented
    with country codes) it can access
    """
    adj_dict = {}
    for row in csvreader:
        country = row['country']
        visa_on_arrival = json.loads(
            row['visa_on_arrival'],
            object_pairs_hook=extract_only_codes
        )
        visa_free_access = json.loads(
            row['visa_free_access'],
            object_pairs_hook=extract_only_codes
        )
        eauth = json.loads(
            row['electronic_travel_authorisation'],
            object_pairs_hook=extract_only_codes
        )
        adj_dict[country] = (
            visa_on_arrival[0] + visa_free_access[0] + eauth[0]
        )

    return adj_dict


def build_index(csvreader: csv.DictReader) -> Dict[str, str]:
    """Builds a dictionary mapping country code to country name
    """
    index_dict = {}
    for row in csvreader:
        code = row['code']
        country_name = row['country']
        index_dict[code] = country_name

    return index_dict


def dict_with_records(
        csvreader: csv.DictReader
) -> Dict[str, CountryRecord]:
    """ Builds a dictionary mapping country code to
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



# Load country codes and names
# index_dict['IT'] should return Italy
# with open(
#         RANK_BY_YEAR_FILE, newline='', encoding='utf-8'
# ) as csvfile:
#     reader = csv.DictReader(csvfile)
#     index_dict = build_index(reader)

# Create a list sorted alphabetically by country name
# sorted_items = sorted(
#     index_dict.items(), key=lambda item: item[1]
# )
# SORTED_COUNTRY_NAMES = [name for code, name in sorted_items]

# Create a dictionary containing a list of visa free countries
# VISA_FREE_COUNTRIES['Italy'] should return ['ES', 'DE', ....]
with open(
        COUNTRY_LISTS_FILE, newline='', encoding='utf-8'
) as csvfile:
    reader = csv.DictReader(csvfile)
    VISA_FREE_COUNTRIES = build_adj_dict(reader)


with open(
        RANK_BY_YEAR_FILE, newline='', encoding='utf-8'
) as csvfile:
    reader = csv.DictReader(csvfile)
    COUNTRY_RECORDS = dict_with_records(reader)

country_names = [
    country_rec.name for country_rec in COUNTRY_RECORDS.values()
]

SORTED_COUNTRY_NAMES = sorted(country_names)
