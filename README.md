<div align="center">

  <h1>🔒 Local HTTPS Development Environment</h1>
  <p><strong>A secure, zero-config local TLS/SSL server environment built in Python for Information Security testing, secure endpoint development, and HTTPS testing.</strong></p>

  <!-- Badges -->
  <a href="https://github.com/Abhimanyu2314/Local-HTTPS-Development-Environment-/stargazers">
    <img src="https://img.shields.io/github/stars/Abhimanyu2314/Local-HTTPS-Development-Environment-?style=for-the-badge&logo=github&color=gold" alt="Stars">
  </a>
  <a href="https://github.com/Abhimanyu2314/Local-HTTPS-Development-Environment-/network/members">
    <img src="https://img.shields.io/github/forks/Abhimanyu2314/Local-HTTPS-Development-Environment-?style=for-the-badge&logo=github&color=blue" alt="Forks">
  </a>
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python Version">
  </a>
  <a href="https://www.openssl.org/">
    <img src="https://img.shields.io/badge/OpenSSL-TLS_1.3-7D4698?style=for-the-badge&logo=openssl&logoColor=white" alt="OpenSSL">
  </a>
  <a href="https://github.com/Abhimanyu2314/Local-HTTPS-Development-Environment-/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge" alt="License">
  </a>

  <br />
  <br />

  <a href="#-overview">Overview</a> •
  <a href="#-key-features">Key Features</a> •
  <a href="#-repository-structure">Repository Structure</a> •
  <a href="#-generating-ssl-certificates">Generating Certificates</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-browser-security-notes">Security Notes</a> •
  <a href="#-author">Author</a>

</div>

---

## 📌 Overview

Testing modern web applications locally often requires **HTTPS encryption** due to security protocols like Progressive Web Apps (PWAs), OAuth redirects, Secure Cookies (`SameSite=None; Secure`), and WebSockets (`wss://`).

This project provides a lightweight, self-contained **Local HTTPS Development Server** utilizing Python's native SSL/TLS modules and OpenSSL-generated X.509 certificates (`cert.pem` & `key.pem`). Developed initially as part of an Information & Network Security (INS) lab, it serves as a template for secure local web service deployment.

---

## ✨ Key Features

- **🛡️ Native TLS/SSL Server:** Runs an encrypted HTTPS server locally (`https://localhost:4443` or `https://127.0.0.1:8443`).
- **🔑 X.509 Certificate Handshake:** Demonstrates public key infrastructure (PKI) fundamentals using self-signed RSA certificates.
- **⚡ Zero External Heavy Frameworks:** Minimalist implementation leveraging Python's built-in `http.server` and `ssl` context modules.
- **🌐 Secure Cookie & API Testing:** Ideal for debugging browser security features that require strict transport security (HSTS) or secure contexts.

---

## 📁 Repository Structure

```text
Local-HTTPS-Development-Environment-/
│
├── ins_lab_task/             # Primary task directory
│   ├── cert.pem              # X.509 SSL Certificate (Public Key)
│   ├── key.pem               # RSA Private Key
│   ├── main.py               # Python HTTPS server implementation
│   └── README.md             # Task documentation
│
└── README.md                 # Root repository documentation
