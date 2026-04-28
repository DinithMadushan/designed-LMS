from flask import Flask, render_template, jsonify
from employee import BCI_Lecture_Employee, BCI_salary_Employee, BCI_part_time_Employee
from course import BCIDegree, BCIDiploma, BCICertificate
from student import BCIdegreeStudent, BCIdiplomaStudent, BCIcertificateStudent
from findSalary import BCIAcademicSalary, BCINonAcademicSalary
from findaverage import BCIDegreeAverage, BCIDiplomaAverage, BCICertificateAverage
from campus import BCIContact
from faculty import BCIFaculties

app = Flask(__name__)

# Initialize data using your classes
def get_employees_data():
    employees = [
        BCI_Lecture_Employee("AE001", "Susrara").to_dict(),
        BCI_Lecture_Employee("AE002", "Waruna").to_dict(),
        BCI_part_time_Employee("NAE022", "Amal Perera").to_dict(),
        BCI_part_time_Employee("NAE123", "Kamal Fernando").to_dict(),
    ]
    return employees

def get_courses_data():
    courses = [
        {"name": "Software Engineering", "code": "BSSE12032", "credits": "4", "fee": "Rs.2,200,000", "type": "Degree"},
        {"name": "Music Therapy", "code": "MT1200", "credits": "3", "fee": "Rs.950,000", "type": "Diploma"},
        {"name": "Graphic Design", "code": "GD56023", "credits": "1", "fee": "Rs.50,000", "type": "Certificate"},
    ]
    return courses

def get_students_data():
    students = [
        BCIdegreeStudent("BSSE241024", "Dinith Madushan", "Software Engineering", "2024", "2002-05-15"),
        BCIdiplomaStudent("MT12012", "Charith Gamage", "Music Therapy", "2025", "2004-03-12"),
        BCIcertificateStudent("GD32012", "Dulni Kodithuwakku", "Graphic Design", "2025", "2005-01-18"),
    ]
    result = []
    for s in students:
        data = s.to_dict()
        # Determine type based on class
        if isinstance(s, BCIdegreeStudent):
            data['type'] = 'Degree'
        elif isinstance(s, BCIdiplomaStudent):
            data['type'] = 'Diploma'
        else:
            data['type'] = 'Certificate'
        result.append(data)
    return result

def get_faculties_data():
    faculties = [
        BCIFaculties("School of Computing").to_dict(),
        BCIFaculties("School of Business").to_dict(),
        BCIFaculties("School of Music").to_dict(),
        BCIFaculties("School of Psychology & Counselling").to_dict(),
        BCIFaculties("Academy of English").to_dict(),
    ]
    return faculties

def get_salary_data():
    academic = [
        BCIAcademicSalary("Susrara", 2000, 6*2*4).to_dict(),
        BCIAcademicSalary("Waruna", 2500, 4*5*4).to_dict(),
    ]
    non_academic = [
        BCINonAcademicSalary("Amal", 25000, 2500).to_dict(),
        BCINonAcademicSalary("Kamal Fernando", 35000, 1500).to_dict(),
    ]
    return {"academic": academic, "non_academic": non_academic}

def get_averages_data():
    averages = [
        BCIDegreeAverage([18, 15, 10], [15, 20, 15], [35, 40, 50]).to_dict(),
        BCIDiplomaAverage([15, 20, 18], [55, 70, 62]).to_dict(),
        BCICertificateAverage([88, 70, 66, 90]).to_dict(),
    ]
    return averages

def get_contact_data():
    contact = BCIContact(
        "Benedict XVI Catholic International Institute of Higher Education, 495 Minuwangoda Road, Bolawalana, Negombo, Sri Lanka",
        "0112326598",
        "info@bci.lk"
    )
    return contact.to_dict()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/employees')
def api_employees():
    employees = [
        BCI_Lecture_Employee("AE001", "Susrara").to_dict(),
        BCI_Lecture_Employee("AE002", "Waruna").to_dict(),
        BCI_part_time_Employee("NAE022", "Amal Perera").to_dict(),
        BCI_part_time_Employee("NAE123", "Kamal Fernando").to_dict(),
    ]
    return jsonify(employees)

@app.route('/api/courses')
def api_courses():
    courses = [
        {"name": "Software Engineering", "code": "BSSE12032", "credits": "4", "fee": "Rs.2,200,000", "type": "Degree"},
        {"name": "Music Therapy", "code": "MT1200", "credits": "3", "fee": "Rs.950,000", "type": "Diploma"},
        {"name": "Graphic Design", "code": "GD56023", "credits": "1", "fee": "Rs.50,000", "type": "Certificate"},
    ]
    return jsonify(courses)

@app.route('/api/students')
def api_students():
    students = [
        BCIdegreeStudent("BSSE241024", "Dinith Madushan", "Software Engineering", "2024", "2002-05-15"),
        BCIdiplomaStudent("MT12012", "Charith Gamage", "Music Therapy", "2025", "2004-03-12"),
        BCIcertificateStudent("GD32012", "Dulni Kodithuwakku", "Graphic Design", "2025", "2005-01-18"),
    ]
    result = []
    for s in students:
        data = s.to_dict()
        if isinstance(s, BCIdegreeStudent):
            data['type'] = 'Degree'
        elif isinstance(s, BCIdiplomaStudent):
            data['type'] = 'Diploma'
        else:
            data['type'] = 'Certificate'
        result.append(data)
    return jsonify(result)

@app.route('/api/faculties')
def api_faculties():
    faculties = [
        BCIFaculties("School of Computing").to_dict(),
        BCIFaculties("School of Business").to_dict(),
        BCIFaculties("School of Music").to_dict(),
        BCIFaculties("School of Psychology & Counselling").to_dict(),
        BCIFaculties("Academy of English").to_dict(),
    ]
    return jsonify(faculties)

@app.route('/api/salary')
def api_salary():
    academic = [
        BCIAcademicSalary("Susrara", 2000, 6*2*4).to_dict(),
        BCIAcademicSalary("Waruna", 2500, 4*5*4).to_dict(),
    ]
    non_academic = [
        BCINonAcademicSalary("Amal", 25000, 2500).to_dict(),
        BCINonAcademicSalary("Kamal Fernando", 35000, 1500).to_dict(),
    ]
    return jsonify({"academic": academic, "non_academic": non_academic})

@app.route('/api/averages')
def api_averages():
    averages = [
        BCIDegreeAverage([18, 15, 10], [15, 20, 15], [35, 40, 50]).to_dict(),
        BCIDiplomaAverage([15, 20, 18], [55, 70, 62]).to_dict(),
        BCICertificateAverage([88, 70, 66, 90]).to_dict(),
    ]
    return jsonify(averages)

@app.route('/api/contact')
def api_contact():
    contact = BCIContact(
        "Benedict XVI Catholic International Institute of Higher Education, 495 Minuwangoda Road, Bolawalana, Negombo, Sri Lanka",
        "0112326598",
        "info@bci.lk"
    )
    return jsonify(contact.to_dict())

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
