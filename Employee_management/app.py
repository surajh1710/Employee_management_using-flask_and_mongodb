# Simple Flask Employee Management App
from flask import Flask, render_template, request, redirect, url_for, flash
from database import EmployeeDB
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'simple-secret-key')
db = EmployeeDB()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/employees')
def employees():
    employees = db.get_all_employees()
    return render_template('employees.html', employees=employees)

@app.route('/add_employee', methods=['GET', 'POST'])
def add_employee():
    if request.method == 'POST':
        employee_data = {
            'name': request.form['name'],
            'email': request.form['email'],
            'phone': request.form['phone'],
            'department': request.form['department'],
            'position': request.form['position'],
            'salary': float(request.form['salary']) if request.form['salary'] else 0,
            'hire_date': request.form['hire_date'],
            'address': request.form['address']
        }
        db.add_employee(employee_data)
        flash(f'Employee {employee_data["name"]} added!', 'success')
        return redirect(url_for('employees'))
    return render_template('add_employee.html')

@app.route('/edit_employee/<employee_id>', methods=['GET', 'POST'])
def edit_employee(employee_id):
    if request.method == 'POST':
        update_data = {
            'name': request.form['name'],
            'email': request.form['email'],
            'phone': request.form['phone'],
            'department': request.form['department'],
            'position': request.form['position'],
            'salary': float(request.form['salary']) if request.form['salary'] else 0,
            'hire_date': request.form['hire_date'],
            'address': request.form['address']
        }
        db.update_employee(employee_id, update_data)
        flash('Employee updated!', 'success')
        return redirect(url_for('employees'))
    
    employee = db.get_employee_by_id(employee_id)
    return render_template('edit_employee.html', employee=employee)

@app.route('/delete_employee/<employee_id>', methods=['POST'])
def delete_employee(employee_id):
    db.delete_employee(employee_id)
    flash('Employee deleted!', 'success')
    return redirect(url_for('employees'))

@app.route('/search')
def search():
    search_term = request.args.get('q', '')
    if search_term:
        employees = db.search_employees(search_term)
        return render_template('employees.html', employees=employees, search_term=search_term)
    return redirect(url_for('employees'))

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
