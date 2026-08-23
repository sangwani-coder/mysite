# mysite

`mysite` is a small, responsive Flask profile-site starter with reusable Jinja templates, service pages, educational guides, contact actions, and an optional Flask-Admin data panel. It can be adapted into a personal site, portfolio, agency site, or service directory.

The project is free to fork, modify, and use for any purpose. Replace the sample copy, links, images, and contact details with your own content before publishing.

## Technology stack

- Python 3
- Flask 3
- Jinja2 templates
- Flask-SQLAlchemy and SQLite
- Flask-Admin
- Bootstrap 4, custom CSS, and vanilla JavaScript
- pytest for tests

## Project structure

| Path | Purpose |
| --- | --- |
| `zyambo/app.py` | Flask application, database models, error handlers, and admin registration |
| `zyambo/views/` | Blueprint route modules |
| `zyambo/templates/` | Jinja page templates |
| `zyambo/static/css/` | Site stylesheets |
| `zyambo/static/js/` | Browser-side JavaScript |
| `zyambo/static/img/` and `zyambo/static/music/` | Local media assets |
| `tests/` | Route and application tests |

## Run locally

```bash
git clone https://github.com/sangwani-coder/mysite.git
cd mysite
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python3 -m zyambo.app
```

Open `http://localhost:5000/`. The application creates the SQLite database in the Flask instance directory on first start.

For development, run:

```bash
pytest
```

## Public routes

| Route | Purpose |
| --- | --- |
| `/` | Home page and service overview |
| `/zyambo/about` | About page |
| `/zyambo/portfolio` | Service overview |
| `/zyambo/business` | Entrepreneurship and technology service |
| `/zyambo/music` | Music tutoring, education, and performance |
| `/zyambo/martial-arts` | Martial arts service |
| `/zyambo/private-investigator` | PESA investigations service |
| `/zyambo/guides` | Educational guide index |
| `/zyambo/guides/music` | Music lessons and education guide |
| `/zyambo/guides/investigations` | Private investigations guide |
| `/zyambo/guides/digital-payments` | Digital payments guide |
| `/zyambo/contact` | Contact options |
| `/status` | Basic application health response |

The old software-engineer URL redirects to About because software engineering is presented as part of the technology background rather than as a separate public page.

## Admin panel

Flask-Admin is registered in `zyambo/app.py` and is available at `/admin/` when the application is running. The current panel exposes these database models:

| Model | Admin purpose |
| --- | --- |
| `User` | User records and relationships |
| `Post` | Post title, body, date, and author |
| `Project` | Project title, URLs, description, and date |
| `MyContact` | Email and phone contact records |

These model views are connected to the application database through `db.session`. The current public profile and guide pages use maintained templates and do not automatically render database records, so update the corresponding templates when changing visible page copy. Add authentication before exposing `/admin/` on a public deployment.

## Customising the project

1. Update shared metadata, navigation, footer, and social links in `zyambo/templates/base.html`.
2. Replace page copy and calls to action in the service and guide templates.
3. Update the visual system in `zyambo/static/css/styles.css` and related stylesheets.
4. Replace local images and audio in `zyambo/static/`.
5. Update or extend route tests in `tests/`.

No command-line console application is included; administration is handled through Flask-Admin.
