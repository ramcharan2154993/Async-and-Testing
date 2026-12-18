import httpx
response=httpx.get("https://api.github.com/users/octocat")
print(response.status_code)
print(response.json())

data=response.json()
print(data["public_repos"])
print(data["name"])
print(response.headers["content-type"])