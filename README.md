# 🌿 Farmer Health AI (Django + Gemini)

AI health assistant for Ethiopian farmers (human, livestock, plant health).
Languages: Amharic, Oromiffa, Tigrinya, Somali. Supports text, image, and voice input.

---

## 🖥️ RUN ON WINDOWS (Local Setup)

Open **Command Prompt (cmd)** or **PowerShell** in the project folder and run these commands ONE BY ONE:

### 1. Create a virtual environment
```
python -m venv venv
```

### 2. Activate it
```
venv\Scripts\activate
```
> If PowerShell blocks it, run: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` then try again.

### 3. Install dependencies
```
pip install -r requirements.txt
```

### 4. Set your Gemini API key (Windows)
```
set GEMINI_API_KEY=YOUR_ACTUAL_GEMINI_API_KEY_HERE
```
> ⚠️ This only lasts for the current terminal session. You'll need to run it every time you open a new terminal — OR edit it directly in `farmerapp/settings.py` (line with `GEMINI_API_KEY`) for local testing.

### 5. Run migrations (sets up the database)
```
python manage.py makemigrations
python manage.py migrate
```

### 6. (Optional) Create admin account
```
python manage.py createsuperuser
```

### 7. Run the server
```
python manage.py runserver
```

### 8. Open in browser
Go to: **http://127.0.0.1:8000/**

To open on your phone (same WiFi):
```
python manage.py runserver 0.0.0.0:8000
```
Then on your phone browser go to: `http://YOUR_LAPTOP_IP:8000` (find your IP with `ipconfig`)

---

## 🔑 Get a Free Gemini API Key

1. Go to https://aistudio.google.com/app/apikey
2. Sign in with Google
3. Click "Create API Key"
4. Copy it and use it in step 4 above

---

## ☁️ DEPLOY FOR FREE (Render.com)

1. Push this project to GitHub (create a new repo, upload all these files)
2. Go to https://render.com → Sign up free
3. Click **New + → Web Service**
4. Connect your GitHub repo
5. Settings:
   - **Build Command**: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
   - **Start Command**: `gunicorn farmerapp.wsgi`
6. Add Environment Variable:
   - Key: `GEMINI_API_KEY` → Value: your key
   - Key: `DEBUG` → Value: `False`
   - Key: `SECRET_KEY` → Value: (any random long string)
7. Click **Create Web Service**
8. Wait ~3 minutes → you get a free public URL like `https://yourapp.onrender.com`

Share that link with farmers via WhatsApp/Telegram! 📱

---

## 📁 Project Structure
```
farmerapp/
├── manage.py
├── requirements.txt
├── Procfile
├── runtime.txt
├── farmerapp/          ← project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── chat/                ← main app
    ├── models.py        ← database (chat history)
    ├── views.py          ← logic + Gemini API calls
    ├── urls.py
    ├── admin.py
    └── templates/chat/
        ├── index.html    ← language/category selector
        └── chat.html      ← chat interface
```

---

## 🛠️ How It Works

1. User picks language (Amharic/Oromiffa/Tigrinya/Somali) and category (Human/Livestock/Plant)
2. User types, speaks, or uploads a photo
3. Django sends it to Google Gemini API with a custom prompt in the chosen language
4. Gemini analyzes (including images) and responds in local language
5. Response shown in chat + saved to database

---

## ⚠️ Notes
- Gemini free tier: 15 requests/minute — fine for small farmer groups
- Voice input uses the browser's built-in speech recognition (works best on Chrome/Android)
- For production, change `SECRET_KEY` and set `DEBUG=False`
