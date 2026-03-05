# 📖 Lab Setup Guide — WSL2 + Kali Linux

## Overview
This guide sets up Kali Linux on Windows using WSL2 (Windows Subsystem for Linux 2).  
This approach is lightweight and works great on machines with 8GB RAM.

---

## ✅ Prerequisites
- Windows 10 (version 2004+) or Windows 11
- At least 8GB RAM
- Admin access on your PC

---

## Step 1 — Enable WSL2

Open **PowerShell as Administrator** and run:

```powershell
wsl --install
```

Then **restart your computer**.

After restart, confirm WSL2 is the default:

```powershell
wsl --set-default-version 2
```

---

## Step 2 — Install Kali Linux

Option A — Via Microsoft Store:
1. Open **Microsoft Store**
2. Search for **"Kali Linux"**
3. Click **Install**

Option B — Via PowerShell:

```powershell
wsl --install -d kali-linux
```

Wait for download to complete (~500MB), then launch Kali and set your username + password.

---

## Step 3 — Update Kali & Install Tools

Inside Kali Linux terminal, run:

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y nmap burpsuite python3 python3-pip curl wget git
```

Install Kali's full tool suite (optional, ~15GB):

```bash
sudo apt install kali-linux-large -y
```

---

## Step 4 — Install Docker (for DVWA)

Inside Kali terminal:

```bash
sudo apt install docker.io -y
sudo service docker start
sudo usermod -aG docker $USER
```

Close and reopen the terminal, then verify:

```bash
docker --version
```

---

## Step 5 — Launch DVWA (Your Target)

```bash
docker run -d -p 80:80 --name dvwa vulnerables/web-dvwa
```

Then open your browser and go to: `http://localhost`

Default credentials:
- **Username:** `admin`
- **Password:** `password`

Click **"Create / Reset Database"** on first login.

---

## ✅ Lab is Ready!

Your environment:
- 🗡️ **Attacker:** Kali Linux (WSL2)
- 🎯 **Target:** DVWA at `http://localhost`

You can now start practising! See `writeups/` for exercises.
