# 🎯 Write-up #1 — Network Scanning with Nmap

**Date:** 2026-03-05
**Category:** Reconnaissance
**Tool:** Nmap 7.95
**Target:** DVWA (localhost — Damn Vulnerable Web Application v1.10)
**Difficulty:** 🟢 Easy

---

## 🎯 Objective

Discover open ports and services running on the target machine (DVWA) using Nmap, and extract useful information about the running services.

---

## 🧠 What is Nmap?

Nmap (Network Mapper) is a free, open-source tool for network discovery and security auditing.  
It's used by both attackers and defenders to understand what services are exposed on a system.  
In a real penetration test, reconnaissance is always the **first phase**.

---

## 🔧 Commands & Real Output

### 1. Service Version Scan — What is running on the target?

```bash
nmap -sV -p 1-1000 127.0.0.1
```

**Real Output:**
```
Starting Nmap 7.95 ( https://nmap.org ) at 2026-03-05 14:12 +08
Nmap scan report for localhost (127.0.0.1)
Host is up (0.0000030s latency).
Not shown: 999 closed tcp ports (reset)
PORT   STATE SERVICE VERSION
80/tcp open  http    Apache httpd 2.4.25 ((Debian))

Nmap done: 1 IP address (1 host up) scanned in 6.32 seconds
```

**Analysis:**
- Only **port 80** is open out of the first 1000 ports
- Running **Apache 2.4.25 on Debian Linux** — an older web server version
- This is the DVWA web application

---

### 2. Aggressive Scan — Extract More Detail from Port 80

```bash
sudo nmap -A -p 80 127.0.0.1
```

**Real Output:**
```
Starting Nmap 7.95 ( https://nmap.org ) at 2026-03-05 14:13 +08
Nmap scan report for localhost (127.0.0.1)
Host is up (0.00013s latency).

PORT   STATE SERVICE VERSION
80/tcp open  http    Apache httpd 2.4.25 ((Debian))
| http-title: Login :: Damn Vulnerable Web Application (DVWA) v1.10 *Develop...
|_Requested resource was login.php
| http-robots.txt: 1 disallowed entry
|_/
| http-cookie-flags:
|   /:
|     PHPSESSID:
|_      httponly flag not set
|_http-server-header: Apache/2.4.25 (Debian)
Device type: general purpose
Running: Linux 2.6.X|5.X
OS details: Linux 2.6.32, Linux 5.0 - 6.2

Nmap done: 1 IP address (1 host up) scanned in 7.67 seconds
```

**Analysis:**
- **Page title confirmed:** DVWA v1.10 — login.php is the entry point
- **`http-robots.txt`** — the site has a `robots.txt` disallowing all crawlers at `/`
  - In real hacking, `robots.txt` often reveals hidden directories!
- **⚠️ Security Finding:** `PHPSESSID` cookie does **not** have the `httponly` flag set
  - This means session cookies could be stolen via **JavaScript (XSS attack)**
  - This is a real vulnerability that we'll exploit in the XSS write-up
- **OS:** Linux (matches our Kali/Docker environment)

---

### 3. Filtered Port Behaviour — Network Interface Scan

```bash
nmap -sV -p 1-1000 172.21.180.44
```

**Real Output:**
```
PORT   STATE    SERVICE VERSION
80/tcp filtered http
```

**Analysis:**
- The WSL2 network interface (`172.21.180.44`) shows port 80 as **filtered**
- `filtered` = a firewall/NAT is blocking direct access on this interface
- The Docker container is correctly bound to `127.0.0.1` (localhost only)
- This demonstrates how **network segmentation** works in practice

---

## 📝 Summary of Findings

| Port | State | Service | Version | Finding |
|------|-------|---------|---------|---------|
| 80 | Open | HTTP | Apache 2.4.25 (Debian) | DVWA v1.10 web app |

### 🔴 Vulnerabilities Identified

| # | Finding | Severity | Details |
|---|---------|----------|---------|
| 1 | Missing `httponly` on PHPSESSID | 🟡 Medium | Session cookie vulnerable to XSS theft |
| 2 | Old Apache version (2.4.25) | 🟡 Medium | Apache 2.4.25 is outdated and may have known CVEs |
| 3 | `robots.txt` exposes path info | 🟢 Low | Disallows `/` — suggests sensitive root content |

---

## 💡 What I Learned

| Flag | Purpose |
|------|---------|
| `nmap -sV` | Detect service/version on open ports |
| `nmap -A` | Aggressive: OS detection + scripts + traceroute |
| `nmap -p 1-1000` | Scan first 1000 ports |
| `filtered` | Port blocked by firewall/NAT |
| `open` | Port accepting connections |

- Reconnaissance reveals information without exploiting anything yet
- Even a simple Nmap scan can uncover real security misconfigurations
- The missing `httponly` flag is a **genuine vulnerability** that maps to **OWASP A02 (Cryptographic Failures)**

---

## ➡️ Next Steps

The **PHPSESSID missing httponly flag** identified here will be exploited in:
- `02-dvwa-xss.md` — Using XSS to steal session cookies
- `02-dvwa-sqli.md` — SQL Injection to bypass authentication
