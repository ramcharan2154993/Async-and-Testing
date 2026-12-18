import httpx
import json
student={
    "name":"ram",
    "age":'25',
    "course":"cse",
    "skills":["coding","cpp","java"],
    "is_student":True
}

response1=json.dumps(student)
print(type(response1))
print(response1)
response2=json.loads(response1)
print(response2["name"],response2["skills"][0])