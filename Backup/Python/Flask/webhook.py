import requests
import json

webhook_url = 'https://webhook.site/06dbaa25-5b8d-4a0b-8c94-ddceaf273123'

data = { 'name': 'DevOps Journey', 
         'Channel URL': 'https://www.youtube.com/channel/UC4Snw5yrSDMXys31I18U3gg' }

r = requests.post(webhook_url, data=json.dumps(data), headers={'Content-Type': 'application/json'})
