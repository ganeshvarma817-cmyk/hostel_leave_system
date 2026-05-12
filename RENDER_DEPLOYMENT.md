# Hostel Leave System - Render Deployment Guide

## 📋 Prerequisites
- GitHub account with this project pushed
- Render account (free tier available)

## 🚀 Deployment Steps

### 1. Push to GitHub
```bash
git init
git add .
git commit -m "Initial commit - ready for Render deployment"
git branch -M main
git remote add origin https://github.com/your-username/hostel_leave_system.git
git push -u origin main
```

### 2. Deploy on Render Using Blueprint
1. Go to [Render Dashboard](https://dashboard.render.com)
2. Click **New +** → **Blueprint**
3. Connect your GitHub repository
4. Click **Deploy**
5. Render will automatically:
   - Create a PostgreSQL database
   - Deploy the web service
   - Run migrations
   - Collect static files

### 3. Manual Deployment (Alternative)
1. Go to [Render](https://render.com)
2. Click **New +** → **Web Service**
3. Connect your GitHub repo
4. Fill in the details:
   - **Name**: hostel-leave-system
   - **Environment**: Python 3.11
   - **Build Command**: `pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --noinput`
   - **Start Command**: `gunicorn hostel_leave_system.wsgi`
5. Click **Create Web Service**

### 4. Configure Environment Variables
In Render Dashboard → Your App → Environment:
- `DEBUG`: `false`
- `SECRET_KEY`: Generate a strong key
- `ALLOWED_HOSTS`: `your-app-name.onrender.com`
- `EMAIL_HOST_USER`: Your Gmail
- `EMAIL_HOST_PASSWORD`: Gmail App Password

### 5. Create PostgreSQL Database
1. In Render → **New +** → **PostgreSQL**
2. **Name**: hostel-db
3. Click **Create**
4. Render will automatically link it to your web service

## 🔧 Important Notes

### Static Files
- Static files are automatically served using WhiteNoise
- No need for separate static file storage

### Database
- SQLite (db.sqlite3) is used locally
- PostgreSQL is automatically used on Render via `DATABASE_URL`

### Email Configuration
- Update your email credentials in environment variables
- Gmail users: Use [App Passwords](https://myaccount.google.com/apppasswords)

### Custom Domain (Optional)
1. Go to Render Dashboard → Your App → Settings
2. Click **Add Custom Domain**
3. Follow the DNS setup instructions

## 🐛 Troubleshooting

### Logs Not Showing
- Check Render Logs in Dashboard
- Check for migration errors: `python manage.py showmigrations`

### Static Files Not Loading
- Try: `python manage.py collectstatic --noinput --clear`

### Database Connection Issues
- Verify DATABASE_URL is set correctly
- Run migrations: `python manage.py migrate`

### Template/500 Errors
- Enable DEBUG temporarily to see actual error
- Check logs in Render dashboard

## 📝 Files Added for Deployment
- `requirements.txt` - Python dependencies
- `Procfile` - Process configuration
- `runtime.txt` - Python version
- `render.yaml` - Blueprint configuration
- `.gitignore` - Git ignore rules
