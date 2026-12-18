import httpx
with httpx.Client() as client:
    r1=client.get("https://api.github.com/users/octocat")
    r2=client.get("https://api.github.com/users/torvalds")

r1.raise_for_status()
r2.raise_for_status()
print(r1.json()['name'])
print(r2.json()['name'])
