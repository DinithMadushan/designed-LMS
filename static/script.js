let coursesData = [];
let studentsData = [];

document.addEventListener('DOMContentLoaded', function() {
    setupNavigation();
    setupFilterButtons();
});

function setupNavigation() {
    const navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const page = this.dataset.page;
            navigateToPage(page);
        });
    });
}

function navigateTo(page) {
    const link = document.querySelector(`[data-page="${page}"]`);
    if (link) link.click();
}

function navigateToPage(page) {
    document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
    document.querySelectorAll('.nav-link').forEach(link => link.classList.remove('active'));
    
    const selectedPage = document.getElementById(page);
    if (selectedPage) {
        selectedPage.classList.add('active');
        document.querySelector(`[data-page="${page}"]`).classList.add('active');
        loadPageData(page);
    }
}

function loadPageData(page) {
    switch(page) {
        case 'employees':
            loadEmployees();
            break;
        case 'courses':
            loadCourses();
            break;
        case 'students':
            loadStudents();
            break;
        case 'faculties':
            loadFaculties();
            break;
        case 'salary':
            loadSalary();
            break;
        case 'averages':
            loadAverages();
            break;
        case 'contact':
            loadContact();
            break;
    }
}

function loadEmployees() {
    fetch('/api/employees')
        .then(response => response.json())
        .then(data => {
            const tbody = document.getElementById('employees-list');
            tbody.innerHTML = '';
            data.forEach(emp => {
                tbody.innerHTML += `<tr><td>${emp.id}</td><td>${emp.name}</td></tr>`;
            });
        });
}

function loadCourses() {
    fetch('/api/courses')
        .then(response => response.json())
        .then(data => {
            coursesData = data;
            displayCourses(data);
        });
}

function displayCourses(data, filter = 'all') {
    const container = document.getElementById('courses-content');
    container.innerHTML = '';
    const filtered = filter === 'all' ? data : data.filter(c => c.type === filter);
    filtered.forEach(course => {
        container.innerHTML += `<div class="course-card">
            <h3>${course.name}</h3>
            <p><strong>Code:</strong> ${course.code}</p>
            <p><strong>Credits:</strong> ${course.credits}</p>
            <p><strong>Fee:</strong> ${course.fee}</p>
            <span class="badge">${course.type}</span>
        </div>`;
    });
}

function loadStudents() {
    fetch('/api/students')
        .then(response => response.json())
        .then(data => {
            studentsData = data;
            displayStudents(data);
        });
}

function displayStudents(data, filter = 'all') {
    const container = document.getElementById('students-content');
    container.innerHTML = '';
    const filtered = filter === 'all' ? data : data.filter(s => s.type === filter);
    filtered.forEach(student => {
        container.innerHTML += `<div class="student-card">
            <h3>${student.name}</h3>
            <p><strong>ID:</strong> ${student.id}</p>
            <p><strong>Course:</strong> ${student.course}</p>
            <p><strong>Batch:</strong> ${student.batch}</p>
            <span class="badge">${student.type}</span>
        </div>`;
    });
}

function loadFaculties() {
    fetch('/api/faculties')
        .then(response => response.json())
        .then(data => {
            const container = document.getElementById('faculties-content');
            container.innerHTML = '';
            data.forEach((faculty, index) => {
                container.innerHTML += `<div class="faculty-item"><h4>${index + 1}. ${faculty.name}</h4></div>`;
            });
        });
}

function loadSalary() {
    fetch('/api/salary')
        .then(response => response.json())
        .then(data => {
            const academicBody = document.getElementById('academic-list');
            const nonAcademicBody = document.getElementById('non-academic-list');
            academicBody.innerHTML = '';
            nonAcademicBody.innerHTML = '';
            data.academic.forEach(emp => {
                academicBody.innerHTML += `<tr><td>${emp.name}</td><td>Rs. ${emp.salary.toLocaleString()}</td></tr>`;
            });
            data.non_academic.forEach(emp => {
                nonAcademicBody.innerHTML += `<tr><td>${emp.name}</td><td>Rs. ${emp.salary.toLocaleString()}</td></tr>`;
            });
        });
}

function loadAverages() {
    fetch('/api/averages')
        .then(response => response.json())
        .then(data => {
            const container = document.getElementById('averages-content');
            container.innerHTML = '';
            data.forEach(avg => {
                container.innerHTML += `<div class="average-card">
                    <h3>${avg.type} Course</h3>
                    <p><strong>Average:</strong> ${avg.average}</p>
                    <p style="font-size: 2rem; color: #667eea; margin-top: 1rem; font-weight: bold;">${avg.average}</p>
                </div>`;
            });
        });
}

function loadContact() {
    fetch('/api/contact')
        .then(response => response.json())
        .then(data => {
            const container = document.getElementById('contact-content');
            container.innerHTML = `<h3>BCI Campus Contact Information</h3>
                <div class="contact-item"><strong>📍 Address:</strong><p>${data.address}</p></div>
                <div class="contact-item"><strong>📞 Phone:</strong><p>${data.phone}</p></div>
                <div class="contact-item"><strong>📧 Email:</strong><p><a href="mailto:${data.email}">${data.email}</a></p></div>`;
        });
}

function setupFilterButtons() {
    document.addEventListener('click', function(e) {
        if (e.target.classList.contains('filter-tab')) {
            const filterTabs = e.target.parentElement.querySelectorAll('.filter-tab');
            filterTabs.forEach(t => t.classList.remove('active'));
            e.target.classList.add('active');
            const filter = e.target.dataset.filter;
            const page = e.target.closest('.page').id;
            if (page === 'courses') displayCourses(coursesData, filter);
            else if (page === 'students') displayStudents(studentsData, filter);
        }
    });
}
