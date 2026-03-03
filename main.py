import os;
import requests;
from dotenv import load_dotenv;
from models.exchange_rate import ExchangeRate;
from cli_converter.cli_parser import convert_parser;
import argparse


parser = argparse.ArgumentParser(description='Get api key from command line arguments');
parser.add_argument('--key', type=str, help='API key for the exchange rate service');

args = parser.parse_args();

if(args.key):
    convert_parser.write_env_file('API_KEY', args.key);

load_dotenv()

api_key = os.getenv('API_KEY');

# Where USD is the base currency you want to use
url = 'https://v6.exchangerate-api.com/v6/' + api_key + '/latest/DKK';

# Making our request
response = requests.get(url);

rates = {}
# if the request is successful, we will get a status code of 200
if(response.status_code == 200):
    data = response.json();
    # We use the pydantic model to validate and parse the data into an ExchangeRate instance
    rates = ExchangeRate.model_validate(data);

    # Example usage of the get_rate and convert methods
    print(rates.get_rate('EUR'));
    print(rates.convert(100, 'EUR'));
    
else:
    print('Error:', response.status_code);
