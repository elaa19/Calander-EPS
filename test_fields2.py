import urllib.request, json, ssl
ssl._create_default_https_context = ssl._create_unverified_context
url = 'https://gis-api.aiesec.org/graphql?access_token=EJ24kzs7Xy-3vvzy62OaEvrcclew4wkA70yh_6xX_RM'
query = """
query {
  __type(name: "Opportunity") {
    fields {
      name
    }
  }
}
"""
req = urllib.request.Request(url, method='POST')
req.add_header('Content-Type', 'application/json')
data = json.dumps({'query': query}).encode('utf-8')
try:
    with urllib.request.urlopen(req, data=data, timeout=10) as response:
        res = json.loads(response.read())
        fields = [f['name'] for f in res['data']['__type']['fields'] if 'date' in f['name']]
        print("Date fields in Opportunity:", fields)
except Exception as e:
    print(e)
