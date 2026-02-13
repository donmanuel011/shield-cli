🔐 Cyber Security Toolkit CLI

A modular, lightweight, and educational Cyber Security Toolkit built using Python.
This CLI application provides essential defensive security tools including:

🔎 Port Scanning

🌐 Web Security Analysis

🔑 Password Strength Auditing

🛡 File Integrity Monitoring (FIM)

🚨 Brute-Force Attack Detection

Designed for students, cybersecurity enthusiasts, and defensive security learning.

📌 Table of Contents

Overview

Features

Installation

Usage Examples

Project Structure

Technical Concepts

Security Notice

Future Improvements

Author

🧠 Overview

Cyber Security Toolkit CLI (CST) is a command-line-based security toolkit that combines multiple defensive security utilities into a single, extensible Python project.

It demonstrates practical implementation of:

Network scanning

HTTP header inspection

Cryptographic hashing

File integrity validation

Log parsing and intrusion detection

Python packaging & CLI architecture

🚀 Features
1️⃣ Port Scanner

A fast multi-threaded TCP scanner.

✔ Capabilities

Custom port ranges

Multi-threaded scanning

Detects open TCP ports

Displays detected service name (basic)

🔹 Example
cst scan ports --target 127.0.0.1 --ports 1-100

🔹 Output
Scanning 127.0.0.1 ports 1-100...
Open ports:
  80/tcp OPEN (HTTP)

2️⃣ Web Security Scanner

Analyzes the security posture of websites.

✔ Checks

HTTPS usage

Server header exposure

Security headers:

Strict-Transport-Security

Content-Security-Policy

X-Frame-Options

X-Content-Type-Options

Referrer-Policy

Permissions-Policy

🔹 Example
cst scan web --url https://example.com

3️⃣ Password Auditor

Evaluates password strength and cryptographic security.

✔ Features

Length validation

Entropy calculation

Common password detection

SHA-256 hashing

bcrypt hashing (optional)

🔹 Example
cst audit password --hash sha256

🔹 Output Includes

Strength rating

Entropy level

Common list match check

Hash output

4️⃣ File Integrity Monitor (FIM)

Creates and verifies file integrity baselines using SHA-256 hashing.

✔ Detects

Added files

Deleted files

Modified files

🔹 Create Baseline
cst fim init --path .

🔹 Check Integrity
cst fim check --path .

5️⃣ Brute-Force Log Detector

Parses authentication logs and detects suspicious repeated login failures.

✔ Capabilities

Counts failed login attempts

Groups by IP

Configurable detection threshold

🔹 Example
cst detect bruteforce --log data/sample_auth.log --threshold 3

🔹 Sample Output
Suspicious IPs:
  192.168.1.10  5 failures
  10.0.0.5      3 failures

🛠 Installation
🔹 Requirements

Python 3.10+

pip

🔹 Clone the Repository
git clone https://github.com/YOUR_USERNAME/cyber-toolkit-cli.git
cd cyber-toolkit-cli

🔹 Install in Editable Mode (Recommended)
python -m pip install -e .


After installation:

cst --help

💻 Usage Examples
# Port Scan
cst scan ports --target 127.0.0.1 --ports 1-100

# Web Scan
cst scan web --url https://example.com

# Password Audit
cst audit password --hash sha256

# File Integrity Monitoring
cst fim init --path .
cst fim check --path .

# Brute Force Detection
cst detect bruteforce --log data/sample_auth.log --threshold 3

📂 Project Structure
cyber-toolkit-cli/
│
├── cst/
│   ├── main.py
│   ├── __main__.py
│   ├── core/
│   │   ├── utils.py
│   │   └── reporter.py
│   │
│   └── commands/
│       ├── ports.py
│       ├── web.py
│       ├── password.py
│       ├── fim.py
│       └── bruteforce.py
│
├── data/
│   ├── common_passwords.txt
│   └── sample_auth.log
│
├── pyproject.toml
└── README.md

🎯 Technical Concepts Demonstrated

Python CLI design using argparse

Multi-threading for performance

TCP socket programming

HTTP header inspection

SHA-256 cryptographic hashing

bcrypt hashing

File integrity monitoring

Log parsing and intrusion detection logic

Python packaging with pyproject.toml

⚠ Security Notice

This toolkit is intended strictly for:

Educational purposes

Security research

Defensive testing on systems you own or have explicit permission to test

Unauthorized scanning or testing of systems without permission is illegal and unethical.

🔮 Future Improvements

JSON report export

Colored CLI output

Service banner grabbing

CVE lookup integration

Docker support

CI/CD integration