# FastAPI Setup Guide

## A. Setup

### 1. Create environment
```
python3 -m venv myenv
```
`myenv` is the name of the virtual environment. It can be any preferred name.

### 2. Activate the environment created in the previous step
```
source myenv/bin/activate
```
To deactivate the environment, use:
```
deactivate
```

### 3. Install FastAPI and Uvicorn server in this environment
```
pip install fastapi uvicorn
```

## B. Start the server

### 1. Run the server
```
uvicorn main:app --reload
```
- `main` is the name of the main file (main.py)
- `app` is the FastAPI application object


# Adding the Database

## C. Add the DB support
- Make sure Postgresql and PgAdmin is intalled on the system and postgresql DBMS is running. 
- Use below command to check running status of postgresql
```
systemctl status postgresql
```

### 1. Install the SQLAlchemy and Postgresql driver in the environment
```
pip install sqlachemy psycopg2
```

