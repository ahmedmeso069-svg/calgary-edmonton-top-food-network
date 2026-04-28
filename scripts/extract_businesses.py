import requests
import csv
import json

API_KEY = 'YOUR_GOOGLE_MAPS_API_KEY'

def extract_business_contacts(keywords, location='Calgary, AB'):
    results = []
    for keyword in keywords:
        url = f'https://maps.googleapis.com/maps/api/place/textsearch/json?query={keyword}+in+{location}&key={API_KEY}'
        response = requests.get(url)
        businesses = response.json().get('results', [])
        for business in businesses:
            data = {
                'business_name': business.get('name'),
                'address': business.get('formatted_address'),
                'phone': '',  # Phone number needs another API call
                'email': '',  # Email not provided by APIs
                'website': business.get('website', 'N/A'),
                'province': 'AB',  # Hardcoded or derived from address
                'city': 'Calgary',  # Hardcoded or derived from address
                'postal_code': '',  # Postal code needs to be parsed
                'category': '',  # Business category needs to be parsed
                'business_type': '',  # Can categorize based on keyword
                'description': '',  # Can include additional info if required
                'google_maps_link': business.get('url')
            }
            results.append(data)
    return results

if __name__ == '__main__':
    english_keywords = ['restaurant', 'cafe', 'store']
    arabic_keywords = ['مطعم', 'مقهى', 'متجر']
    keywords = english_keywords + arabic_keywords
    business_contacts = extract_business_contacts(keywords)
    keys = business_contacts[0].keys() if business_contacts else []
    with open('business_contacts.csv', 'w', newline='', encoding='utf-8') as output_file:
        dict_writer = csv.DictWriter(output_file, keys)
        dict_writer.writeheader() 
        dict_writer.writerows(business_contacts) 
