import httpx
header={
    "Accept":"application/json"
}
with httpx.Client(
    base_url="https://api.github.com",
    timeout=5,
    headers=header
)as client:
    response=client.get("/users/octocat")
    print(response.json()['name'])
    print(response.status_code)