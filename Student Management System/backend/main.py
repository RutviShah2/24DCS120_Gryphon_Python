from fastapi import FastAPI, HTTPException
import psycopg2
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# connection = psycopg2.connect(
#    host='localhost',
#    port='5432',
#    database='postgres',
#     user='postgres',
#     password='RutviShah@2310'
# )

connection=psycopg2.connect(os.getenv('DATABASE_URL'))

class Student(BaseModel):
    id: int
    name: str
    course: str


class StudentUpdate(BaseModel):
    id: int = None
    name: str = None
    course: str = None


# Home
@app.get('/')
def home():
    return {"message": "Welcome to FastAPI!"}


# Get all students
@app.get('/students')
def get_all_students():
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM students')
    rows = cursor.fetchall()

    result = []

    for row in rows:
        result.append({
            'id': row[0],
            'name': row[1],
            'course': row[2]
        })

    cursor.close()

    return result


# Get single student
@app.get('/students/{id}')
def get_single_student(id: int):
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM students WHERE id=%s', (id,))
    row = cursor.fetchone()

    cursor.close()

    if row is None:
        raise HTTPException(status_code=404, detail='ID not found')

    return {
        'id': row[0],
        'name': row[1],
        'course': row[2]
    }


# Create student record
@app.post('/students', status_code=201)
def create_student_record(student: Student):
    cursor = connection.cursor()

    try:
        cursor.execute(
            'INSERT INTO students VALUES (%s, %s, %s)',
            (student.id, student.name, student.course)
        )

        connection.commit()
        return {"message": "Student Record Successfully Created!"}

    except psycopg2.IntegrityError:
        connection.rollback()
        raise HTTPException(status_code=400, detail='ID already exists')

    finally:
        cursor.close()


# Update student record (PUT)
@app.put('/students/{id}')
def update_student_record(id: int, student: Student):
    cursor = connection.cursor()

    try:
        cursor.execute(
            'UPDATE students SET id=%s, name=%s, course=%s WHERE id=%s',
            (student.id, student.name, student.course, id)
        )

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail='Invalid ID')

        connection.commit()

        return {"message": "Record updated successfully!"}

    except psycopg2.IntegrityError:
        connection.rollback()
        raise HTTPException(status_code=400, detail='New ID already exists')

    finally:
        cursor.close()


# Partial update (PATCH)
@app.patch('/students/{id}')
def partial_update(id: int, student: StudentUpdate):
    cursor = connection.cursor()

    try:
        updates = student.dict(exclude_unset=True)

        if len(updates) == 0:
            raise HTTPException(status_code=400, detail='No fields to update')

        cursor.execute('SELECT * FROM students WHERE id=%s', (id,))
        row = cursor.fetchone()

        if row is None:
            raise HTTPException(status_code=404, detail='Invalid ID')

        for field, value in updates.items():
            cursor.execute(
                f'UPDATE students SET {field}=%s WHERE id=%s',
                (value, id)
            )

        connection.commit()

        return {"message": "Record partially updated successfully!"}

    except psycopg2.IntegrityError:
        connection.rollback()
        raise HTTPException(status_code=400, detail='ID already exists')

    finally:
        cursor.close()


# Delete student record
@app.delete('/students/{id}')
def delete_student_record(id: int):
    cursor = connection.cursor()

    try:
        cursor.execute('DELETE FROM students WHERE id=%s', (id,))

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail='Invalid ID')

        connection.commit()

        return {"message": "Student Record Successfully Deleted!"}

    finally:
        cursor.close()
