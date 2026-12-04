# 📒 Learning Log

A personal learning journal built with **Django**. Keep a list of the topics you're learning about, and whenever you learn something new, write an entry summarizing it — so you can always look back at how far you've come.

Each user has their own private log, and the interface comes with a clean, modern look in both **light and dark mode**.

![Learning Log home page](docs/screenshots/home-light.png)

---

## ✨ Features

- **User accounts** — register, log in and log out using Django's built-in authentication.
- **Private topics** — every topic belongs to its owner; other users get a 404 if they try to view, add to or edit it.
- **Journal entries** — add entries to a topic and edit them later; newest entries appear first.
- **Delete topics and entries** — every delete goes through a confirmation page first; deleting a topic also removes all of its entries.
- **Light & dark theme** — follows your system setting by default, with a toggle in the navbar that remembers your choice.
- **Responsive design** — works on desktop, tablet and mobile (Bootstrap 5.3).
- **Admin panel** — manage all topics and entries at `/admin/`.
- **Secrets kept out of code** — `SECRET_KEY`, `DEBUG` and `ALLOWED_HOSTS` are read from a `.env` file.

---

## 📸 Screenshots

### Home page

|                      Light                      |                     Dark                      |
| :---------------------------------------------: | :-------------------------------------------: |
| ![Home, light](docs/screenshots/home-light.png) | ![Home, dark](docs/screenshots/home-dark.png) |

### Your topics

|                        Light                        |                       Dark                        |
| :-------------------------------------------------: | :-----------------------------------------------: |
| ![Topics, light](docs/screenshots/topics-light.png) | ![Topics, dark](docs/screenshots/topics-dark.png) |

### A topic and its entries

|                       Light                       |                      Dark                       |
| :-----------------------------------------------: | :---------------------------------------------: |
| ![Topic, light](docs/screenshots/topic-light.png) | ![Topic, dark](docs/screenshots/topic-dark.png) |

### Writing a new entry

|                           Light                           |                          Dark                           |
| :-------------------------------------------------------: | :-----------------------------------------------------: |
| ![New entry, light](docs/screenshots/new-entry-light.png) | ![New entry, dark](docs/screenshots/new-entry-dark.png) |

### Deleting safely

Nothing is deleted with a single click — you always see what will be removed and can cancel.

|                        Delete an entry                        |                         Delete a topic                          |
| :-----------------------------------------------------------: | :-------------------------------------------------------------: |
| ![Delete entry, dark](docs/screenshots/delete-entry-dark.png) | ![Delete topic, light](docs/screenshots/delete-topic-light.png) |

### Log in and register

|                      Log in                      |                        Register                         |
| :----------------------------------------------: | :-----------------------------------------------------: |
| ![Log in, dark](docs/screenshots/login-dark.png) | ![Register, light](docs/screenshots/register-light.png) |

### On mobile

<img src="docs/screenshots/mobile-topics-dark.png" alt="Topics page on mobile, dark mode" width="300">

---

## 🛠️ Tech stack

| Layer    | Technology                                                                  |
| -------- | --------------------------------------------------------------------------- |
| Backend  | Python 3.11, Django 5.2                                                     |
| Frontend | Django templates, Bootstrap 5.3 (via `django-bootstrap5`), custom CSS theme |
| Database | SQLite (development)                                                        |
| Auth     | `django.contrib.auth`                                                       |

---

## 🚀 Getting started

### 1. Clone the repository

```bash
git clone https://github.com/PranilShingade/learning_log.git
cd learning_log
```

### 2. Create and activate a virtual environment

**Windows**

```bash
python -m venv ll_env
ll_env\Scripts\activate
```

**macOS / Linux**

```bash
python3 -m venv ll_env
source ll_env/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create your `.env` file

Copy the example file and put in your own secret key:

```bash
copy .env.example .env      # Windows
cp .env.example .env        # macOS / Linux
```

Generate a key and paste it into `.env` as `SECRET_KEY`:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Your `.env` should look like this:

```env
SECRET_KEY=your-generated-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 5. Set up the database

```bash
python manage.py migrate
python manage.py createsuperuser   # optional, for the admin panel
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser, register an account and start logging what you learn.

---

## 🗂️ Project structure

```
learning_log/
├── accounts/                  # Registration, login and logout
│   ├── templates/registration/
│   │   ├── login.html
│   │   └── register.html
│   ├── urls.py
│   └── views.py
├── learning_logs/             # Topics and entries
│   ├── migrations/
│   ├── static/learning_logs/css/
│   │   └── style.css          # Custom theme (light + dark)
│   ├── templates/learning_logs/
│   │   ├── base.html          # Navbar, theme toggle, footer
│   │   ├── index.html
│   │   ├── topics.html
│   │   ├── topic.html
│   │   ├── new_topic.html
│   │   ├── new_entry.html
│   │   ├── edit_entry.html
│   │   ├── delete_topic.html  # Confirmation page
│   │   └── delete_entry.html  # Confirmation page
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── ll_project/                # Project settings and root URLs
│   ├── settings.py
│   └── urls.py
├── docs/screenshots/          # Images used in this README
├── .env.example
├── manage.py
└── requirements.txt
```

---

## 🧭 URL overview

| URL                         | Page                                          | Login required |
| --------------------------- | --------------------------------------------- | :------------: |
| `/`                         | Home                                          |                |
| `/accounts/register/`       | Create an account                             |                |
| `/accounts/login/`          | Log in                                        |                |
| `/topics/`                  | All your topics                               |       ✅       |
| `/topics/<id>/`             | One topic and its entries                     |       ✅       |
| `/new_topic/`               | Add a topic                                   |       ✅       |
| `/new_entry/<topic_id>/`    | Add an entry to a topic                       |       ✅       |
| `/edit_entry/<entry_id>/`   | Edit an entry                                 |       ✅       |
| `/delete_topic/<topic_id>/` | Confirm and delete a topic (with its entries) |       ✅       |
| `/delete_entry/<entry_id>/` | Confirm and delete an entry                   |       ✅       |
| `/admin/`                   | Django admin                                  |   Staff only   |

All topic and entry pages check ownership: visiting another user's topic or entry — including its delete page — returns a 404.

---

## 🗺️ Roadmap

- [x] Delete topics and entries
- [ ] Search across entries
- [ ] Automated tests for views and permissions
- [ ] Deploy to a live server (with `DEBUG=False`)

---

## 🙏 Acknowledgements

Based on the _Learning Log_ project from **Python Crash Course** by Eric Matthes, extended with a custom theme, dark mode and environment-based settings.
