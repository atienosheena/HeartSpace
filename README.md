# ♡ HeartSpace

### A Relationship and Personal Growth Companion

HeartSpace is a web-based relationship and personal wellbeing application designed to help people understand their emotions, reflect on their experiences, build healthier relationships, and work towards personal growth.

🌐 **Live Application:** https://heartspace-596p.onrender.com

## ✨ Features

- **User Authentication:** Account registration, login and logout.
- **Personal Dashboard:** A central dashboard for accessing application features.
- **Private Journal:** Create, edit and manage personal journal entries.
- **Mood Tracker:** Record and monitor emotions.
- **AI Companion:** Receive supportive responses to relationship and personal challenges.
- **Personal Growth:** Set, manage and track personal development goals.
- **Relationship Resources:** Access guidance on communication, trust, boundaries, self-love and emotional wellbeing.
- **Administration Dashboard:** Manage users and application content.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Django | Backend web framework |
| HTML5 | Page structure |
| CSS3 | Styling and design |
| JavaScript | Frontend interactivity |
| PostgreSQL | Production database |
| SQLite | Local development database |
| Groq API | AI companion integration |
| Render | Application hosting |
| GitHub | Version control and source code management |

## ⚙️ Local Installation

### 1. Clone the repository

```bash
git clone https://github.com/atienosheena/HeartSpace.git
```

### 2. Navigate into the project

```bash
cd HeartSpace
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key
DEBUG=True
GROQ_API_KEY=your-groq-api-key
```

Keep your secret keys private. Never upload your `.env` file to GitHub.

### 7. Apply database migrations

```bash
python manage.py migrate
```

### 8. Create an administrator account

```bash
python manage.py createsuperuser
```

### 9. Start the development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## 🔐 Security

HeartSpace uses Django authentication and user-specific access controls to protect personal information and content.

Sensitive configuration is managed through environment variables.

## 🚀 Deployment

HeartSpace is deployed on Render and uses Neon PostgreSQL for its production database.

## 👩‍💻 Developer

**Sheena Lorna**

Bachelor of Science in Information and Communication Technology (ICT).

Passionate about technology, software development and building digital solutions that address real-world needs.

## 🎯 Project Vision

HeartSpace aims to provide a supportive digital environment where people can reflect, understand their emotions, develop healthier relationships and pursue personal growth.

## ❤️ HeartSpace

*Your feelings matter. Your growth matters. You matter.*

**A safe space to reflect, connect and grow.** ♡
