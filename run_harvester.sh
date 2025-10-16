#!/bin/bash
# theHarvester Quick Start Script
# Usage: ./run_harvester.sh [options]
# Example: ./run_harvester.sh -d example.com -b google

cd "$(dirname "$0")/theharvester-kali-master"
source venv/bin/activate
python theHarvester.py "$@"

