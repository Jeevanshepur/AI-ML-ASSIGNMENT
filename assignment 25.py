# Install:
# pip install flask pymongo

from flask import Flask, request, jsonify
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["studentDB"]
collection = db["students"]

# CREATE
@app.route("/students", methods=["POST"])
def create_student():

    data = request.json

    collection.insert_one(data)

    return jsonify({"message": "Student Added"})


# READ
@app.route("/students", methods=["GET"])
def get_students():

    students = []

    for student in collection.find():
        student["_id"] = str(student["_id"])
        students.append(student)

    return jsonify(students)


# UPDATE
@app.route("/students/<id>", methods=["PUT"])
def update_student(id):

    data = request.json

    collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": data}
    )

    return jsonify({"message": "Student Updated"})


# DELETE
@app.route("/students/<id>", methods=["DELETE"])
def delete_student(id):

    collection.delete_one({"_id": ObjectId(id)})

    return jsonify({"message": "Student Deleted"})


app.run(debug=True)
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)