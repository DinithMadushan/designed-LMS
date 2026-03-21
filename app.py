from flask import Flask, render_template
from employee import BCI_salary_Employee,BCI_com_basedEmployee,BCI_part_time_Employee,BCI_Lecture_Employee,BCI_Admin_Employee,BCI_Marketing_Employee,BCI_Cleaner_Employee
from course import BCIDegree,BCIDiploma,BCICertificate
from student import BCIdegreeStudent,BCIdiplomaStudent,BCIcertificateStudent
from findSalary import BCIAcademicSalary,BCINonAcademicSalary
from findaverage import BCIDegreeAverage,BCIDiplomaAverage,BCICertificateAverage
from campus import BCIContact
from faculty import BCIFaculties

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/employees')
def employees():
    # Lecturers
    l1 = BCI_Lecture_Employee("AE001","Susrara")
    l2 = BCI_Lecture_Employee("AE002","Waruna")
    lecturers = [l1.to_dict(), l2.to_dict()]

    # Admins
    adm1 = BCI_Admin_Employee("AE001","Susrara")
    adm2 = BCI_Admin_Employee("AE002","Waruna")
    admins = [adm1.to_dict(), adm2.to_dict()]

    # Marketing
    mar1 = BCI_Marketing_Employee("AE001","Susrara")
    mar2 = BCI_Marketing_Employee("AE002","Waruna")
    marketing = [mar1.to_dict(), mar2.to_dict()]

    # Part time
    pe1 = BCI_Cleaner_Employee("NAE022","Amal Perera")
    pe2 = BCI_part_time_Employee("NAE123","Kamal Fernando")
    part_time = [pe1.to_dict(), pe2.to_dict()]

    return render_template('employees.html', lecturers=lecturers, admins=admins, marketing=marketing, part_time=part_time)

@app.route('/courses')
def courses():
    deg = BCIDegree("Software Engineering","BSSE12032","4","Rs.2,200,000")
    dip = BCIDiploma("Music Therapy","MT1200","3","Rs.950,000")
    cert = BCICertificate("Graphic Design","GD56023","1","Rs.50,000")
    courses = [deg.to_dict(), dip.to_dict(), cert.to_dict()]
    return render_template('courses.html', courses=courses)

@app.route('/students')
def students():
    degStud = BCIdegreeStudent("BSSE241024","Dinith Madushan","Software Engineering","2024","2002-05-15")
    dipStud = BCIdiplomaStudent("MT12012","Charith gamage","Music Theraphy","2025","2004-03-12")
    certStud = BCIcertificateStudent("GD32012","Dulni Kodithuwakku","Graphic Design","2025","2005-01-18")
    students = [degStud.to_dict(), dipStud.to_dict(), certStud.to_dict()]
    return render_template('students.html', students=students)

@app.route('/faculties')
def faculties():
    f1 = BCIFaculties("1.School of Computing")
    f2 = BCIFaculties("2.School of Business")
    f3 = BCIFaculties("3.School of Music")
    f4 = BCIFaculties("4.School of Psychology & Counselling")
    f5 = BCIFaculties("5.Academy of English")
    faculties_list = [f1.to_dict(), f2.to_dict(), f3.to_dict(), f4.to_dict(), f5.to_dict()]
    return render_template('faculties.html', faculties=faculties_list)

@app.route('/salaries')
def salaries():
    # Academic
    acad1 = BCIAcademicSalary("Susrara",2000,6*2*4)
    acad2 = BCIAcademicSalary("Waruna",2500,4*5*4)
    academic = [acad1.to_dict(), acad2.to_dict()]

    # Non-academic
    nacad1 = BCINonAcademicSalary("Amal",25000,2500)
    nacad2 = BCINonAcademicSalary("Kamal Fernando",35000,1500)
    non_academic = [nacad1.to_dict(), nacad2.to_dict()]

    return render_template('salaries.html', academic=academic, non_academic=non_academic)

@app.route('/averages')
def averages():
    deg_avg = BCIDegreeAverage([18, 15, 10], [15, 20, 15], [35, 40, 50])
    dip_avg = BCIDiplomaAverage([15,20,18], [55, 70, 62])
    cert_avg = BCICertificateAverage([88,70,66,90])
    avgs = [deg_avg.to_dict(), dip_avg.to_dict(), cert_avg.to_dict()]
    return render_template('averages.html', averages=avgs)

@app.route('/contact')
def contact():
    c1 = BCIContact("Benedict XVI Catholic International Institute of Higher Education,\n                      495, Minuwangoda Road,\n                      Bolawalana, Negombo,\n                      Sri Lanka",
                            "0112326598","info@bci.lk")
    contact = c1.to_dict()
    return render_template('contact.html', contact=contact)

if __name__ == '__main__':
    app.run(debug=True)
