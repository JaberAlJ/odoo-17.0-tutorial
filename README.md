# odoo-17.0-tutorial

## Setup

### 1. Create the virtual environment

```bash
python -m venv venv
```

### 2. Activate your virtual environment

Linux

```bash
source venv/bin/activate
```

Win

```bash
.\venv\Scripts\Activate.ps1
```

### 3. Install Odoo requirements

```bash
pip install -r odoo-17.0/requirements.txt
```

## Running Odoo

### 1. Start PostgreSQL

Linux: Check whether PostgreSQL is running and start it
```bash
sudo systemctl start postgresql
```

```bash
sudo systemctl status postgresql
```

Win: check PostgreSQL is running

1. Press `Win + R`.
2. Type `services.msc`.
3. Find your PostgreSQL service (for example, `postgresql-x64-19`).
4. Check that its status is `Running`.

```bash
psql -U postgres
```

### 2. Run Odoo

Linux

```bash
./odoo-17.0/odoo-bin --addons-path="odoo-17.0/addons,odoo-17.0/odoo/addons" -d rd-demo
```

Win

```bash
python odoo-17.0\odoo-bin --addons-path="odoo-17.0\addons,odoo-17.0\odoo\addons" -d rd-demo --db_user=odoo --db_password=odoo -i base
```

## Log in to Odoo

Open http://localhost:8069/ on browser. Use recommend browser like Chrome, Firefox, or any other browser with development tools.

To log in as the administrator user, use the following credentials:
- email: `admin`
- password: `admin`
