import urllib.request
import json
import ssl
import sys
from datetime import datetime

ssl._create_default_https_context = ssl._create_unverified_context

url = 'https://gis-api.aiesec.org/graphql?access_token=EJ24kzs7Xy-3vvzy62OaEvrcclew4wkA70yh_6xX_RM'

query_template = """
query {
  allOpportunityApplication(
    page: %d
    per_page: 100
    filters: {
      opportunity_committee: 891
      programmes: [7]
      statuses: ["approved", "realized", "finished", "completed"]
    }
  ) {
    data {
      id
      status
      person {
        full_name
        gender
        home_mc { name }
        home_lc { name }
      }
      opportunity {
        title
      }
      experience_start_date
      experience_end_date
      date_realized
    }
    paging {
      total_pages
      current_page
    }
  }
}
"""

all_data = []
page = 1
total_pages = 1

print("Fetching data...")

while page <= total_pages:
    print(f"Fetching page {page} of {total_pages}...")
    query = query_template % page
    req = urllib.request.Request(url, method='POST')
    req.add_header('Content-Type', 'application/json')
    data = json.dumps({'query': query}).encode('utf-8')
    
    try:
        with urllib.request.urlopen(req, data=data, timeout=20) as response:
            res = response.read()
            d = json.loads(res)
            
            page_data = d.get('data', {}).get('allOpportunityApplication', {})
            items = page_data.get('data', [])
            all_data.extend(items)
            
            paging = page_data.get('paging', {})
            total_pages = paging.get('total_pages', 1)
            page += 1
    except Exception as e:
        print('Failed on page', page, ':', e)
        break

print(f"Total records fetched: {len(all_data)}")

# Filter for "this summer" -> generally June, July, August 2026? Wait, current year is 2026.
# Let's write them to a JSON file first.
with open('all_records.json', 'w') as f:
    json.dump(all_data, f, indent=2)

print("Saved to all_records.json")
