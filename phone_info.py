import phonenumbers
from phonenumbers import carrier, geocoder, timezone

print("=" * 50)
print("      PHONE NUMBER INFORMATION")
print("=" * 50)

number = input("Enter phone number (with country code): ")

try:
    parsed = phonenumbers.parse(number)

    print("\nPhone Number:", phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL))
    print("Country:", geocoder.description_for_number(parsed, "en"))
    print("Carrier:", carrier.name_for_number(parsed, "en"))
    print("Time Zone:", ", ".join(timezone.time_zones_for_number(parsed)))
    print("Valid:", phonenumbers.is_valid_number(parsed))

except Exception:
    print("Invalid phone number.")
