import urllib.request, json
import ssl

ssl._create_default_https_context = ssl._create_unverified_context

url = 'https://gis-api.aiesec.org/v2/applications.json?access_token=EJ24kzs7Xy-3vvzy62OaEvrcclew4wkA70yh_6xX_RM&filters[opportunity_committee]=891&filters[status]=approved&filters[product]=7'
try:
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req) as response:
        data = response.read()
        print('Success API v2')
        with open('data.json', 'wb') as f:
            f.write(data)
except Exception as e:
    print('Failed API v2:', e)

