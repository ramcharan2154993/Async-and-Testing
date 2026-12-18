import httpx
try:
   response=httpx.get("https://api.github.com/users/octocat",timeout=4)
   response.raise_for_status()
   print(response.json())
except httpx.TimeoutException as e:
   print("Time out ")
except httpx.HTTPStatusError as e:
   print("status error")
except httpx.RequestError as e:
   print("request error")

data=response.json()
print(data["name"])