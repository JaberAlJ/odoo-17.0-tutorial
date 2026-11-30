# odoo-17.0-tutorial

## Setup

1. Activate your virtual environment

```bash
source venv/bin/activate
```

2. Install Odoo requirements

```bash
pip install -r odoo-17.0/requirements.txt
```

## Running Odoo

1. Start PostgreSQL

```bash
sudo systemctl start postgresql
```

Check whether PostgreSQL is running
```bash
sudo systemctl status postgresql
```

2. Run Odoo

```bash
./odoo-17.0/odoo-bin --addons-path="odoo-17.0/addons,odoo-17.0/odoo/addons" -d rd-demo
```

## Log in to Odoo

Open http://localhost:8069/ on browser. Use recommend browser like Chrome, Firefox, or any other browser with development tools.

To log in as the administrator user, use the following credentials:
- email: `admin`
- password: `admin`
