#!/bin/bash
# Double-click this file to start theHarvester Web Interface
# It will open in your browser automatically!

cd "$(dirname "$0")/theharvester-kali-master"
source venv/bin/activate
python harvester_web.py

