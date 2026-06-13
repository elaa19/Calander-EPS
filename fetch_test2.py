import urllib.request
import json
import ssl
import sys

ssl._create_default_https_context = ssl._create_unverified_context

url = 'https://gis-api.aiesec.org/graphql?access_token=EJ24kzs7Xy-3vvzy62OaEvrcclew4wkA70yh_6xX_RM'
# We might need a GraphQL query if REST v2 is deprecated or returning 0.
# The UI uses GraphQL mostly.
query = """
query {
  allOpportunityApplication(
    filters: {
      opportunity_committee: 891
    }
  ) {
    data {
      id
      status
      person {
        full_name
        gender
      }
      experience_start_date
      experience_end_date
    }
    paging {
      total_items
    }
  }
}
"""

req = urllib.request.Request(url, method='POST')
req.add_header('Content-Type', 'application/json')
data = json.dumps({'query': query}).encode('utf-8')

try:
    with urllib.request.urlopen(req, data=data, timeout=10) as response:
        res = response.read()
        print("Success!")
        d = json.loads(res)
        print("Total items:", d.get('data', {}).get('allOpportunityApplication', {}).get('paging', {}).get('total_items'))
        with open('graphql_data.json', 'w') as f:
            json.dump(d, f, indent=2)
except Exception as e:
    print('Failed:', e)
