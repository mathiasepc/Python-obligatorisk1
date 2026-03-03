import os;
import requests;
from dotenv import load_dotenv;
from models.exchange_rate import ExchangeRate;
from cli_converter.cli_parser import convert_parser;
import argparse
import sys


def main() -> int:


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
    else:
        print('Error:', response.status_code);
    
    while True:
        print('Welcome to the currency converter!');
        print('You can convert from Danish currency to another by entering the amount and the currencies you want to convert from and to.');
        print('How to use: <amount> <currency>');
        print('Exit the program by typing "exit"');
        print('Enter the amount you want to convert:');
    
        for contry_code, rate in rates.conversion_rates.items():
            print('currency: ' + contry_code + ': ' + str(rate));
        
        user_input = input('> ').strip();
        if user_input.lower() == 'exit':
            break;

        parts = user_input.split();
        if len(parts) != 2:
            print('Invalid input. Please enter the amount and currency in the format: <amount> <currency>');
            continue;

        amount, currency = parts;

        if not amount.isdigit():
            print('Invalid amount. Please enter a valid number for the amount.');
            continue;
        if not currency.isalpha():
            print('Invalid currency. Please enter a valid currency code.');
            continue;

        print(f'amount: {amount}, currency: {currency}');

        converted_value = rates.convert(float(amount), currency);
    
        print(f'{amount} DKK is equal to {converted_value} {currency}');

    print('Goodbye!');
    return 0;

if __name__ == "__main__":
    sys.exit(main())