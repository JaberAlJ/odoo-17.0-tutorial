# odoo-17.0-tutorial

## Setup

### 1. Create the virtual environment

```bash
python -m venv venv
```

### 2. Activate your virtual environment

> Linux
>
> ```bash
> source venv/bin/activate
> ```

> Win
> 
> ```bash
> .\venv\Scripts\Activate.ps1
> ```

### 3. Install Odoo requirements

```bash
pip install -r odoo-17.0/requirements.txt
```

## Running Odoo

### 1. Start PostgreSQL

> Linux: Check whether PostgreSQL is running and start it
> ```bash
> sudo systemctl start postgresql
> ```
> 
> ```bash
> sudo systemctl status postgresql
> ```

> Win: check PostgreSQL is running
> 
> 1. Press `Win + R`.
> 2. Type `services.msc`.
> 3. Find your PostgreSQL service (for example, `postgresql-x64-19`).
> 4. Check that its status is `Running`.
> 
> ```bash
> psql -U postgres
> ```

### 2. Run Odoo

- `--addons-path "<directories>"` --> A comma-separated list of directories in which modules are stored. These directories are scanned for modules.
- `-d <database>` --> The database that is going to be use
- `-i <module>` Install some modules before running the server (comma-separated list). This is equivalent to going to Apps in the user interface, and installing the module from there.
- `-u <module>` Update some modules before running the server (comma-separated list). This is equivalent to going to Apps in the user interface, selecting a module, and upgrading it from there.

> Linux
> 
> ```bash
> ./odoo-17.0/odoo-bin --addons-path="odoo-17.0/addons,odoo-17.0/odoo/addons,custom_addons" -d rd-demo -i home_theme -u om_hospital,estate,estate_account,real_estate,awesome_owl,awesome_dashboard,awesome_clicker,awesome_gallery,awesome_kanban --dev xml
> ```

> Win
> 
> ```bash
> python odoo-17.0\odoo-bin --addons-path="odoo-17.0\addons,odoo-17.0\odoo\addons,custom_addons" -d rd-demo --db_user=odoo --db_password=odoo -i base,home_theme -u om_hospital,estate,estate_account,real_estate,awesome_owl,awesome_dashboard,awesome_clicker,awesome_gallery,awesome_kanban --dev xml
> ```

> OR configure IDE configuration.
> 
> Set the following:
>   - The `venv`
>   - The script path `odoo-17.0/odoo-bin`
>   - The script parameters `-c C:\Users\...\odoo-17.0-tutorial\odoo.conf -i base,home_theme`

### 3. Running odoo test

> Linux
> 
> ```bash
> ./odoo-17.0/odoo-bin --addons-path="odoo-17.0/addons,odoo-17.0/odoo/addons,custom_addons" -d rd-demo -u estate --test-tags=/estate --stop-after-init --log-level=test
> ```

> Win
> 
> ```bash
> python odoo-17.0\odoo-bin --addons-path="odoo-17.0\addons,odoo-17.0\odoo\addons,custom_addons" -d rd-demo --db_user=odoo --db_password=odoo -u estate --test-tags=/estate --stop-after-init --log-level=test
> ```

## Log in to Odoo

Open http://localhost:8069/ on browser. Use recommend browser like Chrome, Firefox, or any other browser with development tools.

To log in as the administrator user, use the following credentials:
- email: `admin`
- password: `admin`
