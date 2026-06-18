# PWCracker v1.0.0

<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue.svg" alt="Version">
  <img src="https://img.shields.io/badge/python-3.7+-green.svg" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="License">
</p>

**PWCracker** is a powerful, multi-threaded web password cracking tool with intelligent wordlist generation capabilities. Designed for security researchers and penetration testers.

---

## 🔥 Features

- **4 Attack Modes:**
  - Password Only (Wordlist)
  - Fixed Username + Password Bruteforce
  - Username + Password Full Bruteforce
  - Digit Password (PIN Crack)

- **Intelligent Wordlist Generation:**
  - Character case variations (lower, UPPER, Capitalize)
  - Keyword combinations with separators (_, -, @, !, .)
  - Interleaving algorithms (e.g., `fuza` + `2007` → `f2u0z0a7`)
  - Special character suffix generation

- **High Performance:**
  - Multi-threaded (20 concurrent threads)
  - Session-based HTTP requests
  - Automatic retry mechanism

- **Smart Detection:**
  - Automatic error message detection
  - HTML parsing for login failures
  - Redirect detection

---

## 📦 Installation

```bash
git clone https://github.com/legee007/PWCracker.git
cd PWCracker
pip install -r requirements.txt
```

---

## 🚀 Usage

### Basic Usage

```bash
python PWCracker.py
```

### Attack Modes

#### 1. Password Only
Crack password field using keyword-based wordlist.

```
URL: http://target.com/login
Field: password
Keywords: john, 2007, admin
```

#### 2. Fixed Username + Password
Bruteforce password with a known username.

```
URL: http://target.com/login
Username: admin
Password Keywords: admin, 2007, password
```

#### 3. Username + Password (Full Bruteforce)
Crack both username and password fields.

```
URL: http://target.com/login
Username Keywords: admin, user, root
Password Keywords: password, 2007, admin
```

#### 4. Digit Password (PIN)
Bruteforce numeric passwords (e.g., 4-10 digits).

```
URL: http://target.com/login
Digits: 4
Range: 0000 - 9999
```

---

## 📊 Performance

- **Wordlist Generation:** ~2000+ variants from 2 keywords
- **Speed:** 20 requests/second (multi-threaded)
- **Efficiency:** Automatic stop on success

### Example Benchmark
```
Keywords: fuza, 2007
Wordlist: 2088 variants
Time: 19.18s (408s → 19s with threading)
```

---

## 🧪 Testing

A test Flask application is included for testing purposes:

```bash
python app.py
```

Access: `http://localhost:5000`

---

## 🛡️ Legal Disclaimer

**⚠️ WARNING:** This tool is for educational and authorized security testing purposes ONLY.

- Only use on systems you own or have explicit permission to test
- Unauthorized access to computer systems is illegal
- The author is NOT responsible for misuse of this tool

---

## 📋 Requirements

```
Python 3.7+
requests
```

Install dependencies:
```bash
pip install requests
```

---

## 🔧 Configuration

### Wordlist Customization
Edit `generate_wordlist()` function in `PWCracker.py`:
- Add custom separators
- Modify length filters (default: 4-30 chars)
- Add custom patterns

### Threading
Default: 20 threads
Modify in `crack_*()` functions:
```python
max_workers=20  # Change to desired thread count
```

---

## 📝 Examples

### Example 1: Simple Password Crack
```bash
python PWCracker.py
# Select: 1
# URL: http://localhost:5000
# Keywords: password, 123
```

### Example 2: Full Bruteforce
```bash
python PWCracker.py
# Select: 3
# URL: http://example.com/admin
# Username Keywords: admin, root
# Password Keywords: admin, 2024, password
```

---

## 🐛 Known Issues

- Some sites may have rate limiting (use slower threads)
- Session cookies may cause false positives (tool handles this)
- Complex CAPTCHA systems are not supported

---

## 🤝 Contributing

Contributions are welcome! 

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -am 'Add feature'`)
4. Push to branch (`git push origin feature/amazing`)
5. Open a Pull Request

---

## 📧 Contact

**Author:** LeGee  
**GitHub:** [github.com/legee007](https://github.com/legee007)  
**Telegram:** [t.me/legee7](https://t.me/legee7)

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## ⭐ Support

If you find this tool useful, please consider giving it a star ⭐ on GitHub!

---

<p align="center">Made with ❤️ by LeGee</p>
