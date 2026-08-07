# 🎓 Student Management System

A desktop-based **Student Management System** built with **Python**, **Tkinter**, and **MongoDB**. This application allows users to store and retrieve student records along with student photographs using **MongoDB GridFS**. It supports both **Local MongoDB** and **MongoDB Atlas** through a simple configuration window.

---

## 📖 Features

- ➕ Add new student records
- 🔍 Retrieve student information using PRN
- 🖼️ Upload and display student photographs
- 💾 Store images using MongoDB GridFS
- 🌐 Support for Local MongoDB and MongoDB Atlas
- ⚙️ Database configuration through GUI
- 🧹 Clear form fields with one click
- 🎨 Modern Tkinter interface

---

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **GUI:** Tkinter
- **Database:** MongoDB
- **Database Driver:** PyMongo
- **Image Storage:** GridFS
- **Image Processing:** Pillow (PIL)
- **Environment Variables:** python-dotenv

---

## 📂 Project Structure

```
StudentManagementSystem/
│
├── student_management.py
├── .env
├── requirements.txt
├── README.md
└── screenshots/
```

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/StudentManagementSystem.git
```

### 2. Navigate to the project folder

```bash
cd StudentManagementSystem
```

### 3. Install dependencies

```bash
pip install pymongo pillow python-dotenv
```

---

## ⚙️ Configure MongoDB

Create a `.env` file in the project directory.

### For Local MongoDB

```env
URL=mongodb://localhost:27017/
```

### For MongoDB Atlas

```env
URL=mongodb+srv://<username>:<password>@cluster.mongodb.net/
```

---

## 🗄️ Database

The application automatically uses:

**Database**

```
college_db
```

**Collection**

```
students
```

**Image Storage**

```
GridFS
```

---

## ▶️ Running the Application

```bash
python student_management.py
```

---

## 📝 Student Details Stored

- PRN
- Full Name
- Course
- Year
- Division
- Mobile Number
- Email Address
- Student Photograph

---

## 🖼️ Image Storage

Student photos are stored inside MongoDB using **GridFS** instead of saving them directly in the database document.

---

## 🌐 Database Configuration

The application provides a **Configuration Window** where users can switch between:

- Local MongoDB Server
- MongoDB Atlas Cluster

without modifying the source code.

---

## 📸 Screenshots

Add screenshots inside a `screenshots` folder.

```
screenshots/
├── home.png
├── add_student.png
├── retrieve_student.png
├── configuration.png
└── upload_photo.png
```

Then include them in the README:

```markdown
## Home Screen

![Home](screenshots/home.png)

## Student Form

![Student Form](screenshots/add_student.png)
```

---

## 🚀 Future Enhancements

- ✏️ Update student details
- ❌ Delete student records
- 🔎 Search by Name or Course
- 📄 Export data to PDF
- 📊 Export data to Excel
- 🔐 Login authentication
- 📧 Email notifications
- 📱 QR Code generation
- 📷 Webcam photo capture

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push the branch

```bash
git push origin feature-name
```

5. Create a Pull Request

---

## 📜 License

This project is licensed under the **MIT License**.

---

## 👨‍💻 Author

**Vaibhav**

MCA Student • Python Developer • MongoDB Enthusiast

---

⭐ If you found this project useful, please consider giving it a **Star** on GitHub.
