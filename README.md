
# 🏠 RoomFinder

RoomFinder is a modern **Flask-based Room & Flat Rental Platform** that connects **property owners** with **tenants**.

Owners can publish and manage rental properties with images, pricing, and facilities, while tenants can search, explore, and save rooms according to their requirements.

The platform features a responsive user interface, role-based access control, cloud database integration, and email OTP-based password recovery.

## 🌐 Live Demo

**Visit RoomFinder:** https://roomfinder-18ww.onrender.com/

> The website may take a few moments to load if the Render service is inactive.

---

## ✨ Features

### 🔐 Authentication & Account Management

- User Registration
- Secure Login and Logout
- Role-Based Access (Admin, Owner, Tenant)
- Email OTP-Based Password Recovery using Brevo API
- OTP Verification and Resend OTP
- Change Password
- View and Edit Profile
- Password Hashing using Flask-Bcrypt

### 🏡 Owner Features

- Dedicated Owner Dashboard
- Add New Room Listings
- Upload Multiple Room Images using Cloudinary
- Preview Images Before Uploading
- Edit Own Room Details
- Delete Own Room Listings
- Manage Available and Rented Rooms
- Search and Filter Own Properties
- View Property Statistics
- Track Room Occupancy
- Property Ownership-Based Access Control

### 👤 Tenant Features

- Dedicated Tenant Dashboard
- Explore Registered Rooms
- Search Rooms by City, State, Title, or Room Type
- View Complete Room Details
- View Property Image Gallery
- View Rent, Deposit, and Facilities
- Contact Property Owners
- Save Favourite Rooms
- Remove Saved Rooms

### 👨‍💼 Admin Features

- Dedicated Admin Dashboard
- View Platform Statistics
- Manage Registered Users
- Manage Room Listings
- Search Users and Properties
- Delete Users and Room Listings
- Monitor Available and Rented Rooms

### 🎨 User Interface

- Modern and Responsive Homepage
- Redesigned Login and Registration Pages
- Role-Based Navigation Bar
- Interactive Dashboard Cards
- Responsive Property Listings
- Fullscreen Property Image Gallery
- Password Visibility Toggle
- Password Strength Indicator
- Interactive Confirmation Dialogs
- Loading Indicators
- Mobile-Friendly Design

---

## 🛠 Tech Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Backend Framework | Flask |
| Frontend | HTML5, CSS3, JavaScript |
| UI Framework | Bootstrap 5 |
| Icons | Bootstrap Icons |
| Template Engine | Jinja2 |
| Database | Cloud-Hosted MySQL-Compatible Database |
| Database Connector | MySQL Connector/Python |
| Database Security | SSL/TLS |
| Authentication | Flask-Bcrypt, Flask Sessions |
| Email Service | Brevo Transactional Email API |
| HTTP Requests | Requests |
| Image Storage | Cloudinary |
| Environment Management | Python-dotenv |
| Production Server | Gunicorn |
| Deployment | Render |
| Version Control | Git and GitHub |

---

## 🏗 System Architecture

```text
                    User Browser
                         |
                         v
              HTML / CSS / JavaScript
                         |
                         v
                  Flask Application
                         |
        +----------------+----------------+
        |                |                |
        v                v                v
   MySQL Database    Cloudinary       Brevo API
    (SSL/TLS)       Image Storage    OTP Emails
```

---

## 📁 Project Structure

```text
RoomFinder/
│
├── app.py
├── config.py
├── requirements.txt
├── Procfile
├── README.md
├── .gitignore
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── images/
│       ├── hero-home.jpg
│       ├── single-room.jpg
│       ├── apartment.jpg
│       ├── pg-sharing.jpg
│       └── login-room.jpg
│
└── templates/
    ├── base.html
    ├── index.html
    ├── login.html
    ├── register.html
    ├── forgot_password.html
    ├── verify_otp.html
    ├── reset_password.html
    ├── owner.html
    ├── tenant_dashboard.html
    ├── admin.html
    ├── admin_users.html
    ├── admin_rooms.html
    ├── add_room.html
    ├── edit_room.html
    ├── my_rooms.html
    ├── room_details.html
    ├── saved_rooms.html
    ├── profile.html
    ├── edit_profile.html
    └── change_password.html
```

---

## 🚀 Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ArmanKumar13/roomfinder.git
cd roomfinder
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Create a `.env` File

Create a `.env` file in the project root directory and configure the following environment variables:

```env
# Database Configuration

MYSQL_HOST=your_database_host
MYSQL_PORT=your_database_port
MYSQL_USER=your_database_username
MYSQL_PASSWORD=your_database_password
MYSQL_DB=roomfinder
MYSQL_SSL_CA=path_to_ca_certificate

# Flask Security

SECRET_KEY=your_secret_key

# Brevo Email API

BREVO_API_KEY=your_brevo_api_key
BREVO_SENDER_EMAIL=your_verified_sender_email
BREVO_SENDER_NAME=RoomFinder

# Cloudinary Configuration

CLOUDINARY_CLOUD_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_cloudinary_api_key
CLOUDINARY_API_SECRET=your_cloudinary_api_secret
```

> Replace the placeholder values with your own credentials. Never upload your actual `.env` file to GitHub.

### 6. Configure the Database

- Create or connect to a MySQL-compatible database.
- Import the required database tables.
- Configure the database credentials in `.env`.
- Provide the correct SSL CA certificate path.

### 7. Configure Brevo Email API

- Create a Brevo account.
- Verify your sender email address.
- Generate a Brevo API key with transactional email permissions.
- Add the API key and verified sender email to `.env`.

Brevo is used to deliver password recovery OTP emails through its HTTPS API without relying on SMTP.

### 8. Configure Cloudinary

- Create a Cloudinary account.
- Obtain your Cloud Name, API Key, and API Secret.
- Add the credentials to your `.env` file.

Cloudinary is used to store and manage uploaded property images.

### 9. Run the Application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

---

## ☁️ Deployment (Render)

RoomFinder is deployed on Render using Gunicorn as the production WSGI server.

### Build Command

```bash
pip install -r requirements.txt
```

### Start Command

```bash
gunicorn app:app --bind 0.0.0.0:$PORT
```

### Environment Variables

Configure the following environment variables in your Render Web Service:

```text
MYSQL_HOST
MYSQL_PORT
MYSQL_USER
MYSQL_PASSWORD
MYSQL_DB
MYSQL_SSL_CA

SECRET_KEY

BREVO_API_KEY
BREVO_SENDER_EMAIL
BREVO_SENDER_NAME

CLOUDINARY_CLOUD_NAME
CLOUDINARY_API_KEY
CLOUDINARY_API_SECRET
```

Ensure that the database SSL certificate is accessible at the configured path on Render.

### Deployment Workflow

```text
Local Development
        |
        v
   Git Commit
        |
        v
   GitHub Push
        |
        v
 Render Deployment
        |
        v
   Live Website
```

---

## 🔒 Security

RoomFinder implements the following security measures:

- Password hashing using Flask-Bcrypt.
- Session-based user authentication.
- Role-based access control.
- Property ownership verification before editing or deleting rooms.
- Email OTP-based password recovery.
- Cryptographically generated OTPs.
- OTP expiration and verification attempt limits.
- Resend OTP cooldown.
- Parameterized SQL queries.
- SSL/TLS-secured database connections.
- Image file extension validation.
- Environment-based credential management.

Sensitive credentials must never be committed to GitHub.

## 🔮 Future Enhancements

- Google Maps Integration
- Advanced Room Search Filters
- Property Ratings and Reviews
- Direct Owner-Tenant Messaging
- Email Notifications
- Property Recommendation System

---

## 📌 Important Notes

- Property images uploaded by owners are stored in Cloudinary.
- Static website images are stored in the `static/images/` directory.
- Database records are stored in a cloud-hosted database.
- The deployed website operates independently of the developer's local computer.
- Local environment files, virtual environments, and cache files should be excluded using `.gitignore`.

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

## 📄 Project Purpose

This project is created for **learning, academic, and portfolio purposes**.

---

## 👨‍💻 Author

**Arman Kumar**

- GitHub: https://github.com/ArmanKumar13
- Project: https://github.com/ArmanKumar13/roomfinder
- Live Website: https://roomfinder-18ww.onrender.com/

---

⭐ If you found this project useful, please consider giving it a **Star** on GitHub!
