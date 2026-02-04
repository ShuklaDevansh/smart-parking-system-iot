# 🚀 Pushing to GitHub with VS Code - Step by Step Guide

This guide will help you push your Smart Parking System project to GitHub using Visual Studio Code.

## Prerequisites

- Visual Studio Code installed
- Git installed on your system
- GitHub account created

## Part 1: Install Git (if not already installed)

### Windows
1. Download Git from [git-scm.com](https://git-scm.com/download/win)
2. Run installer with default settings
3. Restart VS Code

### Linux/Mac
```bash
# Ubuntu/Debian
sudo apt-get install git

# Mac
brew install git
```

Verify installation:
```bash
git --version
```

## Part 2: Configure Git

Open Terminal in VS Code (`Ctrl+` \` or View → Terminal):

```bash
# Set your name
git config --global user.name "Your Name"

# Set your email (use your GitHub email)
git config --global user.email "your.email@example.com"

# Verify
git config --list
```

## Part 3: Create GitHub Repository

### Option A: Using GitHub Website

1. Go to [github.com](https://github.com)
2. Click **"+"** → **"New repository"**
3. Fill in details:
   - **Repository name**: `smart-parking-system`
   - **Description**: Smart Parking System with License Plate Recognition
   - **Visibility**: Public (or Private)
   - **DO NOT** initialize with README (we already have one)
4. Click **"Create repository"**
5. **Keep this page open** - you'll need the URL

## Part 4: Prepare Your Project in VS Code

### 1. Open Project in VS Code

```bash
# If using command line
cd path/to/smart-parking-system
code .
```

Or: File → Open Folder → Select `smart-parking-system`

### 2. Initialize Git Repository

Open Terminal in VS Code:

```bash
# Initialize git (if not already done)
git init

# Check status
git status
```

### 3. Review Files

Check the file explorer on the left. You should see:
- ✓ Green files: Ready to commit
- ? Gray files: Untracked
- Modified files will show 'M'

### 4. Stage All Files

In Terminal:
```bash
# Stage all files
git add .

# Or stage specific files
git add README.md
git add src/

# Check what's staged
git status
```

### 5. Make First Commit

```bash
# Commit with message
git commit -m "Initial commit: Smart Parking System with license plate detection"
```

## Part 5: Connect to GitHub

### Get Repository URL

From GitHub page, copy the URL. It looks like:
```
https://github.com/yourusername/smart-parking-system.git
```

### Link to Remote Repository

In VS Code Terminal:

```bash
# Add remote origin (replace with YOUR GitHub URL)
git remote add origin https://github.com/yourusername/smart-parking-system.git

# Verify remote
git remote -v
```

### Rename Branch to 'main' (if needed)

```bash
# Check current branch
git branch

# Rename to main if it's 'master'
git branch -M main
```

## Part 6: Push to GitHub

### First Push

```bash
# Push to GitHub
git push -u origin main
```

**If you get authentication errors**, see Authentication section below.

### Success!

You should see:
```
Enumerating objects: 25, done.
Counting objects: 100% (25/25), done.
...
To https://github.com/yourusername/smart-parking-system.git
 * [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

## Part 7: Verify on GitHub

1. Go to your repository page on GitHub
2. Refresh the page
3. You should see all your files!

## Part 8: Future Updates

### Using VS Code GUI

#### Method 1: Source Control Panel

1. Click **Source Control** icon (left sidebar) or `Ctrl+Shift+G`
2. You'll see changed files listed
3. Click **"+"** next to files to stage them (or "+ Stage All Changes")
4. Type commit message in the text box
5. Click **✓ Commit**
6. Click **"⋯"** → **Push**

#### Method 2: Command Palette

1. Press `Ctrl+Shift+P` (Windows/Linux) or `Cmd+Shift+P` (Mac)
2. Type "Git: Stage All Changes"
3. Press `Ctrl+Shift+P` again
4. Type "Git: Commit"
5. Enter commit message
6. Press `Ctrl+Shift+P` again
7. Type "Git: Push"

### Using Terminal

```bash
# 1. Check what changed
git status

# 2. Stage changes
git add .
# Or stage specific files
git add src/license_plate_detector.py

# 3. Commit
git commit -m "Add new feature: motion detection"

# 4. Push to GitHub
git push
```

## Part 9: Authentication

### Option 1: Personal Access Token (Recommended)

1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click **"Generate new token (classic)"**
3. Give it a name: "Smart Parking System"
4. Select scopes: Check **"repo"**
5. Click **"Generate token"**
6. **COPY THE TOKEN** (you won't see it again!)

When pushing, use:
- Username: Your GitHub username
- Password: **Paste the token** (not your GitHub password)

### Option 2: GitHub CLI

```bash
# Install GitHub CLI
# Then authenticate
gh auth login
```

Follow the prompts.

### Option 3: SSH Keys

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your.email@example.com"

# Copy public key
cat ~/.ssh/id_ed25519.pub

# Add to GitHub: Settings → SSH and GPG keys → New SSH key
```

Update remote URL:
```bash
git remote set-url origin git@github.com:yourusername/smart-parking-system.git
```

## Part 10: Common VS Code Git Commands

### Viewing Changes
- Click file in Source Control panel to see diff
- Or right-click file → **"Open Changes"**

### Discarding Changes
- Right-click file → **"Discard Changes"**
- Or use: `git checkout -- filename`

### Creating Branches
```bash
# Create and switch to new branch
git checkout -b feature/new-feature

# Or use VS Code: Click branch name in bottom-left → Create new branch
```

### Pull Latest Changes
```bash
git pull
# Or VS Code: "⋯" menu → Pull
```

## Part 11: Useful VS Code Extensions

Install these for better Git experience:

1. **GitLens** - Supercharged Git
2. **Git Graph** - Visual commit graph
3. **Git History** - View git log

Install: `Ctrl+Shift+X` → Search → Install

## Quick Reference Card

| Action | Command | VS Code Shortcut |
|--------|---------|------------------|
| Open Source Control | - | `Ctrl+Shift+G` |
| Stage All | `git add .` | Click "+" in SC panel |
| Commit | `git commit -m "msg"` | Enter message + ✓ |
| Push | `git push` | "⋯" → Push |
| Pull | `git pull` | "⋯" → Pull |
| Status | `git status` | View SC panel |
| View Changes | - | Click file in SC |

## Troubleshooting

### "fatal: not a git repository"
```bash
git init
```

### "Permission denied"
- Use Personal Access Token instead of password
- Or set up SSH keys

### "Updates were rejected"
```bash
# Pull first, then push
git pull origin main
git push origin main
```

### Large files error
```bash
# Remove from staging
git rm --cached large-file.img

# Add to .gitignore
echo "*.img" >> .gitignore
```

### Merge conflicts
1. VS Code will show conflicts in files
2. Click "Accept Current" or "Accept Incoming" or manually edit
3. Stage resolved files
4. Commit

## Best Practices

✅ **DO:**
- Commit often with clear messages
- Pull before push
- Use `.gitignore` for sensitive files
- Review changes before committing
- Use branches for new features

❌ **DON'T:**
- Commit large binary files
- Commit sensitive data (API keys, passwords)
- Commit generated files (logs, cache)
- Use vague commit messages
- Force push to shared branches

## Example Workflow

```bash
# Daily workflow
git pull                                    # Get latest changes
# ... make your changes ...
git status                                  # Check what changed
git add .                                   # Stage all changes
git commit -m "Add hourly statistics"      # Commit
git push                                    # Push to GitHub
```

---

**Need Help?** 
- VS Code Git docs: https://code.visualstudio.com/docs/sourcecontrol/overview
- Git handbook: https://guides.github.com/introduction/git-handbook/

