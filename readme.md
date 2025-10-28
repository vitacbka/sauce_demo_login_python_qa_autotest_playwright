# 🧪 Playwright UI Tests for Sauce Demo

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-4527A0?style=for-the-badge&logo=playwright&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-3A7EBF?style=for-the-badge&logo=pytest&logoColor=white)
---
UI test automation for [Sauce Demo](https://www.saucedemo.com/) using:
- **Playwright** (Python) + **pytest**
- **Allure** reporting
- **Page Object Model**
- **Configurable credentials**

---
🧪 Test Scenarios
✅ Positive login with valid credentials

❌ Negative login tests (empty fields)

❌ Error message validation

---

## 🚀 Quick Start

### 1. 🔑 Get Credentials
Visit [https://www.saucedemo.com/](https://www.saucedemo.com/) - credentials are shown on login page:

**Username:** `standard_user`  
**Password:** `secret_sauce`

### 2. ⚙️ Create `properties.conf`
Create `properties.conf` in project root:

```ini
[app]
base_url = https://www.saucedemo.com/

[credentials]
valid_username = standard_user
valid_password = secret_sauce
```

3. 📦 Install & Run
```
pip install -r requirements.txt

pytest

pytest --alluredir=allure-results

allure serve allure-results
```