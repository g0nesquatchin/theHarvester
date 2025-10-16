#!/bin/bash
# Double-click this file to start theHarvester Web Interface
# Opens in your browser automatically!

cd "$(dirname "$0")/theharvester-kali-master"
source venv/bin/activate
python harvester_web.py

