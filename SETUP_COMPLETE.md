# theHarvester - Setup Complete! ✅

theHarvester is now installed and ready to use for OSINT gathering.

## Quick Start

### Option 1: Using the Helper Script
```bash
cd "/Users/nathan/Desktop/Code/OSINT things"
./run_harvester.sh -d <domain> -b <source>
```

### Option 2: Direct Usage
```bash
cd "/Users/nathan/Desktop/Code/OSINT things/theharvester-kali-master"
source venv/bin/activate
python theHarvester.py -d <domain> -b <source>
```

## Basic Examples

### Search a domain using multiple sources
```bash
./run_harvester.sh -d example.com -b google,bing,yahoo
```

### Search with limit
```bash
./run_harvester.sh -d example.com -b crtsh -l 100
```

### Save results to file
```bash
./run_harvester.sh -d example.com -b all -f results
```

### Search without API keys (free sources)
```bash
./run_harvester.sh -d example.com -b crtsh,duckduckgo,hackertarget
```

## Available Sources (No API Key Required)
- `crtsh` - Certificate transparency logs
- `duckduckgo` - DuckDuckGo search
- `hackertarget` - Online scanners
- `otx` - AlienVault Open Threat Exchange
- `rapiddns` - DNS query tool
- `threatminer` - Threat intelligence
- `urlscan` - URL scanner
- `certspotter` - Certificate monitoring

## Common Options
- `-d DOMAIN` - Target domain (required)
- `-b SOURCE` - Data source(s) to use (required)
- `-l LIMIT` - Limit number of results (default: 500)
- `-f FILENAME` - Save results to XML/JSON
- `-c` - Perform DNS brute force
- `-n` - Enable DNS server lookup
- `-h` - Show full help menu

## API Keys (Optional)
Some sources require API keys for enhanced functionality. Configure them in:
`~/.theHarvester/api-keys.yaml`

See: https://github.com/laramies/theHarvester/wiki/Installation#api-keys

## Full Help
```bash
./run_harvester.sh -h
```

## Installation Details
- Python Version: 3.13.0
- Virtual Environment: `theharvester-kali-master/venv/`
- Playwright browsers: Installed
- All dependencies: Installed

## Notes
- The tool has been tested and is working correctly
- First run created default config at `~/.theHarvester/`
- Use `-q` flag to suppress API key warnings if not using paid sources


