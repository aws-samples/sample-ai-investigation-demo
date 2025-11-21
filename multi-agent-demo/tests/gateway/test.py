import requests
response = requests.post(
    'https://ap-southeast-1riin9nobk.auth.ap-southeast-1.amazoncognito.com/oauth2/token',
    data="grant_type=client_credentials&client_id=REMOVED_CLIENT_ID&client_secret=REMOVED_CLIENT_SECRET&scope=default-m2m-resource-server-yryktv/read",
    headers={'Content-Type': 'application/x-www-form-urlencoded'}
)
print(response.json())