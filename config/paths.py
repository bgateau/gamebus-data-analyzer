"""
Path configurations for the GameBus-HealthBehaviorMining project.
"""
import os
import sys

wd = sys._MEIPASS if hasattr(sys, "_MEIPASS") else os.path.abspath(os.path.dirname(__file__))
#print(f"Working directory: {wd}")
#print(f"Current os.getcwd: {os.getcwd()}")

# Get the project root directory
PROJECT_ROOT = wd
print(f"Project root directory: {PROJECT_ROOT}")
RESULT_ROOT = os.path.abspath(".")
print(f"Result root directory: {RESULT_ROOT}")

# Data directories
RAW_DATA_DIR = os.path.join(RESULT_ROOT, "data_raw")
CONFIG_DIR = os.path.join(PROJECT_ROOT, "config")


# Define default paths
USERS_FILE_PATH = os.path.join(PROJECT_ROOT, "config", "users.xlsx")
print(f"Users file path: {USERS_FILE_PATH}")
OUTPUT_PATH = RAW_DATA_DIR

# Ensure directories exist
for directory in [RAW_DATA_DIR]:
    os.makedirs(directory, exist_ok=True) 
