# Findora — Smart Local Business Discovery Platform

Findora is a full-stack web application that helps users discover trusted
local businesses near them. Built as a BCA Final Year Mini Project using
**Flask + MySQL**, with a premium, startup-style front end.

---

## ✨ Features

- 🔍 Search & filter businesses by name, category, and city
- ⭐ Ratings & reviews from verified users
- ❤️ Save favorite businesses
- 🗺️ Business location on an interactive map (Leaflet.js + OpenStreetMap)
- 🏪 Business owner dashboard to list & manage businesses
- 🛡️ Admin dashboard to approve/reject listings, manage users & categories
- 🌗 Dark mode, glassmorphism UI, scroll animations, toast notifications

---

## 🧱 Tech Stack

| Layer      | Technology                          |
|------------|--------------------------------------|
| Frontend   | HTML5, CSS3, JavaScript (ES6), Bootstrap 5 |
| Backend    | Python Flask                        |
| Database   | MySQL                               |
| Libraries  | Font Awesome, Chart.js, Leaflet.js  |

---

## 📁 Folder Structure

```
Findora/
├── static/
│   ├── css/style.css
│   ├── js/main.js
│   ├── images/
│   └── uploads/            # user-uploaded images (profile, business, etc.)
├── templates/               # all Jinja2 HTML templates
├── models/                  # database models (User, Business, Category...)
├── routes/                  # Flask blueprints (auth, main, user, owner, admin)
├── database/
│   ├── db.py                # DB connection helper
│   └── schema.sql           # MySQL schema + seed data
├── utils/                   # decorators & helper functions
├── app.py                   # application entrypoint
├── config.py                # configuration
├── create_admin.py          # script to create the first admin account
├── requirements.txt
└── README.md
```

---

## 🚀 Setup Instructions (VS Code / Local Machine)

### 1. Prerequisites
- Python 3.10+
- MySQL Server (e.g. via XAMPP, WAMP, or a standalone MySQL install)
- VS Code (recommended extensions: Python, MySQL)

### 2. Clone / Open the Project
Open the `Findora` folder in VS Code.

### 3. Create a Virtual Environment
```bash
python -m venv venv

# Activate it:
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Set Up the Database
1. Start your MySQL/MariaDB server.
2. Import the schema:
   ```bash
   mysql -u root -p < database/schema.sql
   ```
   (This creates the `findora_db` database, all tables, and seeds default categories.)

3. **Create a dedicated database user** (recommended, especially on MariaDB —
   see the troubleshooting note below for why):
   ```sql
   CREATE USER 'findora'@'localhost' IDENTIFIED BY 'your_password';
   GRANT ALL PRIVILEGES ON findora_db.* TO 'findora'@'localhost';
   FLUSH PRIVILEGES;
   ```

### 6. Configure Environment Variables
Copy `.env.example` to `.env` and update it with your MySQL credentials:
```bash
cp .env.example .env
```
Edit `.env` to use the dedicated user you just created:
```
MYSQL_HOST=localhost
MYSQL_USER=findora
MYSQL_PASSWORD=your_password
MYSQL_DB=findora_db
```

### 7. Create Your Admin Account
```bash
python create_admin.py
```
Follow the prompts to set an admin email & password.

### 8. Run the Application
```bash
python app.py
```
Visit **http://127.0.0.1:5000** in your browser.

---

## 👤 User Roles

| Role     | Access                                                       |
|----------|----------------------------------------------------------------|
| Guest    | Browse, search, view business details                        |
| User     | Register, review, rate, save favorites                        |
| Owner    | List & manage own businesses                                  |
| Admin    | Approve/reject listings, manage users & categories, analytics |

---

## 🗄️ Database Tables

`users`, `business_owners`, `businesses`, `business_images`, `categories`,
`reviews`, `favorites`, `admins` — all connected with proper foreign keys
(see `database/schema.sql` for the full ERD-equivalent structure).

---

## 🎓 Notes for Viva / Demonstration

- The app uses the **Flask Blueprint pattern** for modular routing
  (`auth`, `main`, `user`, `owner`, `admin`), keeping each role's logic isolated.
- Passwords are hashed with **Werkzeug's `generate_password_hash`** — never stored in plain text.
- File uploads are validated by extension and saved with UUID filenames to prevent collisions.
- Business listings require **admin approval** before appearing publicly, simulating a real moderation workflow.
- The database layer uses raw parameterized SQL via **PyMySQL** (no ORM), making the queries transparent and easy to explain during a viva.

---

## 🛠️ Troubleshooting

**`Access denied for user 'root'@'localhost'` when the app tries to connect,
even though `mysql -u root -p` works fine from the terminal.**

This happens on fresh MariaDB installs (very common on Linux/WSL). The
`root` account is set up with the `unix_socket` auth plugin, which only
works for local command-line connections — not for TCP connections like
the ones PyMySQL (and therefore Flask) makes. Fix it by using a dedicated
app user instead of `root`, as shown in step 5 above. This was confirmed
while test-running this exact project.

**`Can't connect to local server through socket '/var/run/mysqld/mysqld.sock'`**

Your MySQL/MariaDB service isn't running. Start it with:
- Windows (XAMPP/WAMP): start MySQL from the control panel
- macOS: `brew services start mariadb` (or `mysql`)
- Linux: `sudo service mariadb start` or `sudo systemctl start mariadb`

**Port 5000 already in use**

Another process is using port 5000 (common on macOS due to AirPlay Receiver).
Either stop that process, or change the port in `app.py`:
```python
app.run(debug=True, host="0.0.0.0", port=5001)
```

**Uploaded images not showing**

Make sure the `static/uploads/` folder exists and is writable — it's created
automatically on first upload, but check folder permissions if it fails.

---

## 📌 Future Improvements (optional talking points)
- Email verification & password reset
- Business analytics dashboard (views, review trends)
- Real-time chat between users and business owners
- Payment integration for premium/featured listings

---

Built with ❤️ as a BCA Final Year Mini Project.
