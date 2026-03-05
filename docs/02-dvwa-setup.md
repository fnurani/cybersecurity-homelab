# 🎯 DVWA Setup Guide — Your Practice Target

## What is DVWA?

**DVWA (Damn Vulnerable Web Application)** is a PHP web app intentionally built with security holes so you can safely practice:
- SQL Injection
- Cross-Site Scripting (XSS)
- File Inclusion
- Command Injection
- And more!

---

## ✅ Prerequisites

- Kali Linux running via WSL2
- Docker installed (see `01-lab-setup.md`)

---

## Step 1 — Pull and Run DVWA

In your Kali Linux terminal:

```bash
# Pull the DVWA Docker image
docker pull vulnerables/web-dvwa

# Run it on port 80
docker run -d -p 80:80 --name dvwa vulnerables/web-dvwa
```

Verify it's running:

```bash
docker ps
```

You should see `dvwa` listed as a running container.

---

## Step 2 — Access DVWA

Open your **Windows browser** and go to:

```
http://localhost
```

Or from inside Kali:

```bash
curl http://localhost | grep -i dvwa
```

---

## Step 3 — First Login & Database Setup

1. Go to `http://localhost`
2. Login with:
   - **Username:** `admin`
   - **Password:** `password`
3. Click **"Create / Reset Database"**
4. You'll be redirected back to login — log in again

---

## Step 4 — Set Security Level

1. Click **"DVWA Security"** in the left menu
2. Set security level to **"Low"** for practice
3. Click **Submit**

> 💡 Start on Low, then challenge yourself on Medium and High later!

---

## Step 5 — Stopping / Starting DVWA

```bash
# Stop DVWA
docker stop dvwa

# Start again later
docker start dvwa

# Remove completely (to start fresh)
docker rm -f dvwa
```

---

## ✅ You're Ready to Practice!

Go through the exercises in `writeups/` to start hacking DVWA legally and safely.
