# 🚀 Quick Start Guide - VS Code to GitHub

**Time Required**: 10-15 minutes  
**Difficulty**: Beginner-friendly

## Prerequisites (One-Time Setup)

1. **Install VS Code**: Download from [code.visualstudio.com](https://code.visualstudio.com/)
2. **Install Git**: Download from [git-scm.com](https://git-scm.com/)
3. **Create GitHub Account**: Sign up at [github.com](https://github.com/)

## Step-by-Step Upload Process

### 🏁 Step 1: Configure Git (First Time Only)

Open VS Code Terminal (`Ctrl+` ` ):

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### 📦 Step 2: Open Project in VS Code

1. Open VS Code
2. **File** → **Open Folder**
3. Select `smart-parking-system` folder
4. Click **Select Folder**

### 🌐 Step 3: Create GitHub Repository

1. Go to [github.com](https://github.com)
2. Click **"+"** (top right) → **"New repository"**
3. Fill in:
   - **Name**: `smart-parking-system`
   - **Description**: Smart Parking System with License Plate Recognition
   - **Visibility**: Public
   - **UNCHECK** "Initialize with README"
4. Click **"Create repository"**
5. **Copy the repository URL** (keep page open)

### 🔗 Step 4: Initialize and Connect

In VS Code Terminal:

```bash
# Initialize Git
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: Smart Parking System"

# Add remote (REPLACE with YOUR URL)
git remote add origin https://github.com/YOUR_USERNAME/smart-parking-system.git

# Set branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

### ✅ Step 5: Verify

1. Go back to your GitHub repository page
2. Refresh (F5)
3. You should see all your files! 🎉

## For Future Updates

### Quick Method (Using VS Code GUI)

1. Make changes to your files
2. Click **Source Control** icon (left sidebar)
3. Review changed files
4. Type a commit message (e.g., "Add new feature")
5. Click **✓ Commit**
6. Click **⋯** (more actions) → **Push**

### Terminal Method

```bash
git add .
git commit -m "Your commit message"
git push
```

## Authentication

When pushing for the first time, you'll need to authenticate:

**Option 1: Personal Access Token** (Recommended)

1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token (classic)
3. Name: "Smart Parking System"
4. Check: **repo** (full control)
5. Generate token
6. **COPY IT** (you won't see it again!)
7. When Git asks for password, paste the token

**Option 2: GitHub Desktop** (Easiest)

1. Download [GitHub Desktop](https://desktop.github.com/)
2. Sign in
3. Use it instead of command line

## Troubleshooting

**"fatal: not a git repository"**
```bash
git init
```

**"Permission denied"**
- Use Personal Access Token as password
- NOT your GitHub password

**"Updates were rejected"**
```bash
git pull origin main
git push origin main
```

## Common Commands

| Action | Command |
|--------|---------|
| Check status | `git status` |
| Add files | `git add .` |
| Commit | `git commit -m "message"` |
| Push | `git push` |
| Pull | `git pull` |

## Need More Help?

- **Detailed Guide**: See `docs/GITHUB_VSCODE_GUIDE.md`
- **Checklist**: See `GITHUB_UPLOAD_CHECKLIST.md`
- **Setup Issues**: See `docs/SETUP_GUIDE.md`

## 🎯 Your Next Steps

1. ✅ Upload to GitHub (you just did this!)
2. 📝 Update README with your GitHub username
3. 🔑 Add your ThingSpeak API key to `src/cloud_uploader.py`
4. 🧪 Test on your Raspberry Pi
5. 🌟 Star your repository
6. 📢 Share your project!

---

**Congratulations on setting up your GitHub repository! 🎉**

Remember: 
- Commit often
- Write clear commit messages
- Never commit sensitive data
- Pull before you push
