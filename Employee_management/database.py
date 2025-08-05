# Simple MongoDB database operations
from pymongo import MongoClient
from bson import ObjectId
import os

class EmployeeDB:
    def __init__(self):
        # Use cloud MongoDB Atlas URI if available, otherwise local
        mongo_uri = os.environ.get('MONGO_URI', "mongodb://localhost:27017/")
        self.client = MongoClient(mongo_uri)
        self.db = self.client['employee_management']
        self.employees = self.db['employees']
    
    def add_employee(self, data):
        return self.employees.insert_one(data).inserted_id
    
    def get_all_employees(self):
        return list(self.employees.find())
    
    def get_employee_by_id(self, employee_id):
        return self.employees.find_one({"_id": ObjectId(employee_id)})
    
    def update_employee(self, employee_id, data):
        return self.employees.update_one({"_id": ObjectId(employee_id)}, {"$set": data})
    
    def delete_employee(self, employee_id):
        return self.employees.delete_one({"_id": ObjectId(employee_id)})
    
    def search_employees(self, search_term):
        query = {"$or": [
            {"name": {"$regex": search_term, "$options": "i"}},
            {"email": {"$regex": search_term, "$options": "i"}},
            {"department": {"$regex": search_term, "$options": "i"}}
        ]}
        return list(self.employees.find(query))
