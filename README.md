# Certification Management System

A full-stack web application built with **Django** and **Tailwind CSS** that allows admins to manage online courses, issue digital certificates, and validate them using QR codes. This project is ideal for educational institutions, training centers, or online course platforms.

## 🔹 Features

- Create, edit, and manage courses.
- Issue dynamic PDF certificates for enrolled students.
- QR code-based certificate validation for authenticity.
- Intuitive admin dashboard for managing courses and certificates.
- Responsive design using Tailwind CSS.

## 🔹 Tech Stack

- **Backend:** Django, Python
- **Frontend:** HTML, CSS, Tailwind CSS
- **Database:** SQLite
- **Other Tools:** QR Code Generation Library, Django Admin

## 🔹 Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/certification-system.git
Navigate to the project folder:

bash
Copy code
cd certification-system
Create a virtual environment:

bash
Copy code
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Apply migrations:

bash
Copy code
python manage.py migrate
Run the development server:

bash
Copy code
python manage.py runserver
Open your browser and visit http://127.0.0.1:8000/

🔹 Usage
Log in as admin to create courses and manage certificates.

Generate certificates dynamically for students.

Use QR code scanner to validate certificates online.

🔹 Future Enhancements
Integrate user registration and student dashboard.

Add email notifications for certificate delivery.

Switch to PostgreSQL for production.

Add advanced analytics and reporting for courses.

🔹 Author
Maharaf Hossen
