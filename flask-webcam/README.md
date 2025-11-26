## Run Project
### Run Virtual Environment
```
$cd project-folder

$pipenv shell
```
### Run Flask File
```
$python3 flask-webcam.py
```
### Access via url
```
Running on http://127.0.0.1:5000/index
```
### Generate Requirements
```
$pip freeze > requirements.txt
```
### Install Requirements
```
$pip install -r requirements.txt
```
### Troubleshoot
Macbook M1: Reset Camera Permission to Allow Terminal Accessing Camera
```
$tccutil reset Camera
```
