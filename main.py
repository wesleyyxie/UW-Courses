import requests
import json
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("API_KEY")
print(API_KEY)
BASE_URL = "https://openapi.data.uwaterloo.ca/v3"

def uw_get(endpoint):
    response = requests.get(
        f"{BASE_URL}/{endpoint}",
        headers={"x-api-key": API_KEY}
    )
    response.raise_for_status()
    return response.json()

# Examples
course_ids_s26 = uw_get("ClassSchedules/1265")
courses_res_s26 = uw_get("Courses/1265")
def get_courses(course_ids, courses_res):
    courses_by_id = {}
    for i in course_ids:
        for c in courses_res:
            if i == c["courseId"]:
                if i in courses_by_id:
                    try:
                        uw_get("ClassSchedules/1265/" + c["subjectCode"] +"/" + c["catalogNumber"])
                        print("replacing: " + c["subjectCode"] +" "+ c["catalogNumber"])
                    except:
                        break
                course = {}
                course["subjectCode"] = c["subjectCode"]
                course["catalogNumber"] = c["catalogNumber"]
                courses_by_id[i] = course
    courses = []
    for i in courses_by_id:
        course = {}
        course["subjectCode"] = courses_by_id[i]["subjectCode"]
        course["catalogNumber"] = courses_by_id[i]["catalogNumber"]
        course["id"] = i
        courses.append(course)

    return courses
courses = get_courses(course_ids_s26, courses_res_s26)
with open("example.json", 'w') as outfile:
    json.dump(courses, outfile, indent=2)