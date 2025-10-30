
# pip install requests

import requests

API_URL = "http://18.217.81.33:3000/api/project.all"
api_key = "RHyHOSmBOrHLvMWtRpnhwuDzDQWnBDkfRKYjcoFRRbWSWFipDkgiXSjCCwSUGpue"
app_name = "jobportal-backend-bdill3"


def get_application_id():
   """Fetch Application ID"""
   headers = {
       "accept": "application/json",
       "x-api-key": api_key,
   }
   req = requests.get(API_URL, headers=headers, timeout=30)
   req.raise_for_status()
   data = req.json()
   # Safely iterate and find the requested application by name
   for project in data or []:
       environments = project.get("environments", [])
       for env in environments:
           applications = env.get("applications", [])
           for app in applications:
               if app.get("appName") == app_name:
                   print(app.get("applicationId"))
   return req.content

get_application_id()

