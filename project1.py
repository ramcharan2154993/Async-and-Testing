import httpx

def fetch_user(client, username):
    response = client.get(f"/users/{username}")
    response.raise_for_status()
    return response.json()

def user_data(data):
    print(data)

print("""
================================
       GITHUB USER FETCHER
================================
""")

with httpx.Client(base_url="https://api.github.com", timeout=5) as client:
    username = input("Enter user name: ")

    try:
        data = fetch_user(client, username)
        print("Username     :", data['login'])
        print("Name         :", data['name'])
        print("Public repos :", data['public_repos'])
        print("Followers    :", data['followers'])
        print("Following    :", data['following'])
        print("Github url   :",data['html_url'])
        print("company      :",data.get("company") or "not provided")

        print("USER_DATA::")
        user_data(data)
        print("================================")

    except httpx.HTTPStatusError as e:
        print("HTTP error:", e.response.status_code)
    except httpx.TimeoutException:
        print("Time exceeded")
    except httpx.RequestError:
        print("Error in making the request")