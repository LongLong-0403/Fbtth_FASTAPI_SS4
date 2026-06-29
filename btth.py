from fastapi import FastAPI,HTTPException 

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
def get_courses(): 
    return {
        "message":"Lấy toàn bộ khóa học thành công", 
        "data":courses
    }

@app.get("/courses/search")
def get_courses_search(mode :str = None,category:str = None): 
    result = courses
    
    if mode: 
        result = [i for i in result if mode == i["mode"]]
    if category: 
        result = [i for i in result if category == i["category"]]
    return result
@app.get("/courses/{course_id}")
def get_course_id(course_id:int):
    for i in courses: 
        if course_id == i["id"]: 
            return {
                "message":"Tìm thấy id",
                "data":i
            }
    else: 
        return {
            "message":"Không tìm thấy khóa học!!"
        }

