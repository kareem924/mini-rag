Mini RAG App — Development Setup
This guide explains how to install Miniconda and Python inside WSL Ubuntu and configure VS Code for Linux development.
1. Prerequisites
- Windows with WSL 2 and Ubuntu installed.
- VS Code with the WSL extension installed.
- Internet connection.
Run all commands below in the Ubuntu terminal, not Windows PowerShell or CMD.
2. Prepare Ubuntu
sudo apt update
sudo apt install -y wget ca-certificates
uname -m
The installer below assumes x86_64 (Intel/AMD). For aarch64, replace x86_64 in the installer filename with aarch64.
3. Download and install Miniconda
cd ~
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh -O miniconda.sh
sha256sum miniconda.sh
Compare the checksum with the corresponding installer in the official Miniconda archive before proceeding.
bash miniconda.sh
- Review and accept the license if you agree.
- Accept the default installation location (~/miniconda3).
- Allow the installer to initialize Conda when prompted.
Reload the shell and verify the installation:
source ~/.bashrc
conda --version
conda info --base
The base directory should be under your Linux home directory.
4. Install Python and create a virtual environment
Miniconda includes Python, so a separate system-wide Python installation is not required. Create an isolated environment for this project:
conda create -n mini-rag-app python=3.12 pip -y
conda activate mini-rag-app
If prompted about repository terms, review them before accepting.

Verify the environment:
python --version
which python
python -m pip --version
Expected Python version: 3.12.x.

Expected interpreter path: ~/miniconda3/envs/mini-rag-app/bin/python (shown as an absolute path).
5. Open the project in VS Code
Navigate to your project directory. For example, if the project is on the Windows K: drive:
cd /mnt/k/Study/AI/LLM-Projects/mini-rag-app
code .
Adjust the path if your project is stored elsewhere.

In VS Code:
1. Confirm the bottom-left remote indicator shows WSL: Ubuntu.
2. Install the Python extension in the WSL environment if needed.
3. Press Ctrl + Shift + P and choose Python: Select Interpreter.
4. Select the mini-rag-app Conda environment.
6. Install project dependencies
If the repository contains a requirements.txt file, run:
conda activate mini-rag-app
python -m pip install -r requirements.txt
7. Verify Linux execution
In the VS Code integrated terminal:
uname -s
python -c "import platform, sys; print(platform.system()); print(sys.executable)"
The operating system should be Linux, and the interpreter should be inside the Linux Conda environment.
8. Useful Conda commands
Command	Description
conda env list	List environments
conda activate mini-rag-app	Activate the project environment
conda deactivate	Leave the current environment
conda list	List installed packages
conda config --set auto_activate_base false	Disable automatic base activation
9. Troubleshooting
Conda command not found
~/miniconda3/bin/conda init bash
source ~/.bashrc
conda --version
Windows drive path not found
Run ls /mnt to check mounted drives. Use lowercase drive letters, such as /mnt/k, rather than /mnt/K.
Windows Python is being used instead of Linux Python
Reopen the project using the VS Code command WSL: Reopen Folder in WSL, activate the Conda environment, and select its Linux interpreter again.