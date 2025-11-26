### Install Python Tkinter
```
$brew install tcl-tk
$pyenv uninstall 3.12.5
$pyenv install 3.12.5
```
```
$vi ~/.zshrc

PYTHON_CONFIGURE_OPTS="--enable-shared"

$source ~/.zshrc
```
### Python Virtual Environment (venv)
Create project
```
$python -m venv project_folder
```
Activate the Virtual Environment
```
$cd project_folder/bin/
$source activate
```
Deactivate and Remove Virtual Environment
```
$deactivate
$rm -r project_folder
```
### Install Python PyQT in M1

Create Virtula Env using PipEnv
```
$cd project_folder
$pipenv shell
```
Install PyQt
```
$pip install pyside6
```
### PyInstaller to Create Installer
Install
```
$pip install pyinstaller
```
Create executable
```
$pyinstall --onefile your_program.py
```
