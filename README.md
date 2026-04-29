# Project Setup and Execution Guide

This document outlines the procedure for initializing the software environment and executing a baseline test run. 

---

## 🛠 Installation & Initialization

For first-time users, the environment must be bootstrapped using the provided shell scripts. 

### 1. Primary Environment Setup
Execute the main setup script to initialize core paths and environment variables. Run this at once for the first time run:
```bash
./setup_env.sh
```

### 2. Dependency Configuration
After the primary environment is initialized, run the following scripts to configure your dependencies:
```bash
./setup_voms.sh
./setup_micromamba.sh
```

---

## 🚀 Usage

Once the setup is complete, you can verify the installation by running the standard example provided in the repository.

### Example Run
To initiate a test execution, use the following command:
```bash
./example_run.sh
```

### Download all file list
```bash
python run_TTW_WtoQQ.py
```



