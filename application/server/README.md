#Overview
Holds the source code for the flask REST API backend, used for connecting to the Database and processing general API requests that are not handled
by sveltekit's builtin router.

### Installation and setup:

#### Setup Virtualenv (Optional but highly recommended):
Windows:
```bash
python -m venv env
.env/Scripts/Activate
```
Other:
```bash
virtualenv env
. env/bin/activate
```

#### Install Required packages:
```bash
pip install -r requirements.txt
```

### Update packages:
#### IMPORTANT: Do not do this step unless you are deveoping the backend AND you have already run the install packages step
#### IMPORTANT: Make sure you are in the VIRTUALENV before doing this!
```bash
pip freeze > requirements.txt
```



### Running the Server (locally):
#### When starting a new session (if using virtualenv):
```bash
./env/Scripts/Activate
```
#### in order to activate your python virtual environment with all of the packages you installed
#### Start Server:
```bash
python routes.py
```
