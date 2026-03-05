# 🛡️ Cybersecurity Home Lab

> A personal cybersecurity lab environment built on WSL2 + Kali Linux + DVWA to practice ethical hacking and security concepts.

---

## 🎯 Objectives

- Build a safe, isolated environment to practice offensive and defensive security
- Develop hands-on skills in network scanning, vulnerability assessment, and web exploitation
- Document findings and techniques to reinforce learning

---

## 🧰 Lab Environment

| Component | Details |
|-----------|---------|
| **Host OS** | Windows 11 (Huawei MateBook D16) |
| **CPU** | Intel i5-12450H |
| **RAM** | 8GB |
| **Attack Machine** | Kali Linux (via WSL2) |
| **Target Machine** | DVWA (Damn Vulnerable Web Application via Docker) |
| **Network** | WSL2 internal virtual network |

---

## 📁 Repository Structure

```
cybersecurity-homelab/
│
├── docs/
│   ├── 01-lab-setup.md         # WSL2 + Kali Linux setup guide
│   ├── 02-dvwa-setup.md        # DVWA target setup guide
│   └── 03-tools-overview.md    # Overview of tools used
│
├── writeups/
│   ├── 01-nmap-scanning.md     # Network scanning exercise
│   ├── 02-dvwa-sqli.md         # SQL Injection on DVWA
│   └── 03-dvwa-xss.md          # XSS attack on DVWA
│
├── scripts/
│   └── port_scanner.py         # Simple Python port scanner
│
└── README.md
```

---

## 📚 Exercises Completed

| # | Exercise | Category | Difficulty | Status |
|---|----------|----------|------------|--------|
| 1 | Network Scanning with Nmap | Reconnaissance | 🟢 Easy | ✅ Done |
| 2 | SQL Injection (DVWA) | Web Exploitation | 🟡 Medium | 🔄 In Progress |
| 3 | Cross-Site Scripting (DVWA) | Web Exploitation | 🟡 Medium | ⬜ Planned |

---

## 🛠️ Tools Used

- **Nmap** — Network scanner
- **Burp Suite** — Web proxy / interceptor
- **DVWA** — Vulnerable web app for practice
- **Python 3** — Scripting and automation

---

## 📜 Certifications In Progress

- [ ] CompTIA Security+
- [ ] TryHackMe SOC Level 1 Path

---

## ⚠️ Disclaimer

> This lab is for **educational purposes only**. All activities are performed in a controlled, isolated environment. Never use these techniques on systems you do not own or have explicit permission to test.

---

## 👤 About Me

Aspiring cybersecurity professional based in **Malaysia 🇲🇾**, working towards my first role as a SOC Analyst or Junior Security Analyst.

- 🌐 [TryHackMe Profile](#) *(add your link)*
- 💼 [LinkedIn](#) *(add your link)*
