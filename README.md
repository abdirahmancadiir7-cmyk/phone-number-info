# Phone Number Information

A Python application that retrieves basic information about a phone number. The project displays the country, carrier, time zone, and validity of a phone number using the phonenumbers library.

## Features

- Validate phone numbers
- Detect country
- Detect mobile carrier
- Display time zone
- International number formatting

## Requirements

- Python 3.x

## Installation

Clone the repository:

```bash
git clone https://github.com/abdirahmancadiir7-cmyk/phone-number-info.git
```

Move into the project directory:

```bash
cd phone-number-info
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python3 phone_info.py
```

## Example

```text
Enter phone number:
+14155552671

Phone Number: +1 415-555-2671
Country: United States
Carrier: Verizon
Time Zone: America/Los_Angeles
Valid: True
```

## Future Improvements

- Detect line type
- Export results to JSON
- GUI version
- Batch phone number lookup
- API integration

## License

This project is licensed under the MIT License.
