#!/bin/bash
# theHarvester Easy Menu Interface
# No coding experience required!

clear
echo "================================================"
echo "    theHarvester - Easy OSINT Tool"
echo "    Simple Menu Interface"
echo "================================================"
echo ""

# Function to show the menu
show_menu() {
    echo ""
    echo "What would you like to search for?"
    echo ""
    echo "1) Quick Search - Fast results from free sources"
    echo "2) Deep Search - Comprehensive search (takes longer)"
    echo "3) Find Subdomains Only"
    echo "4) Find Emails Only"
    echo "5) Custom Search - Choose your own sources"
    echo "6) Help - Learn about the tool"
    echo "7) Exit"
    echo ""
}

# Function to get domain
get_domain() {
    echo ""
    echo -n "Enter the domain to search (example: tesla.com): "
    read domain
    if [ -z "$domain" ]; then
        echo "Error: Domain cannot be empty!"
        get_domain
    fi
}

# Function to get result limit
get_limit() {
    echo ""
    echo "How many results do you want? (default: 100)"
    echo "1) 50 results (fast)"
    echo "2) 100 results (recommended)"
    echo "3) 500 results (thorough)"
    echo "4) Custom number"
    echo -n "Choose (1-4): "
    read limit_choice
    
    case $limit_choice in
        1) limit=50;;
        2) limit=100;;
        3) limit=500;;
        4) 
            echo -n "Enter custom limit: "
            read limit
            ;;
        *) limit=100;;
    esac
}

# Function to ask about saving
ask_save() {
    echo ""
    echo -n "Save results to a file? (y/n): "
    read save_choice
    
    if [ "$save_choice" = "y" ] || [ "$save_choice" = "Y" ]; then
        echo -n "Enter filename (without extension): "
        read filename
        if [ -z "$filename" ]; then
            filename="harvester_results_$(date +%Y%m%d_%H%M%S)"
        fi
        save_flag="-f $filename"
        echo "Results will be saved to: ${filename}.json and ${filename}.xml"
    else
        save_flag=""
    fi
}

# Navigate to the right directory
cd "$(dirname "$0")/theharvester-kali-master"

# Main menu loop
while true; do
    show_menu
    echo -n "Choose an option (1-7): "
    read choice
    
    case $choice in
        1)
            # Quick Search
            clear
            echo "=== Quick Search ==="
            get_domain
            get_limit
            ask_save
            
            echo ""
            echo "Starting quick search on $domain..."
            echo "This will use: Certificate logs, DNS records, and URL scans"
            echo ""
            
            source venv/bin/activate
            python theHarvester.py -d "$domain" -b crtsh,hackertarget,rapiddns -l "$limit" $save_flag
            
            echo ""
            echo "Search complete! Press Enter to continue..."
            read
            ;;
            
        2)
            # Deep Search
            clear
            echo "=== Deep Search ==="
            get_domain
            get_limit
            ask_save
            
            echo ""
            echo "Starting deep search on $domain..."
            echo "This will use multiple sources and may take several minutes..."
            echo ""
            
            source venv/bin/activate
            python theHarvester.py -d "$domain" -b crtsh,hackertarget,otx,rapiddns,urlscan,certspotter,threatminer,duckduckgo -l "$limit" $save_flag
            
            echo ""
            echo "Search complete! Press Enter to continue..."
            read
            ;;
            
        3)
            # Subdomains Only
            clear
            echo "=== Find Subdomains ==="
            get_domain
            get_limit
            ask_save
            
            echo ""
            echo "Searching for subdomains of $domain..."
            echo ""
            
            source venv/bin/activate
            python theHarvester.py -d "$domain" -b crtsh,rapiddns,certspotter -l "$limit" $save_flag
            
            echo ""
            echo "Search complete! Press Enter to continue..."
            read
            ;;
            
        4)
            # Emails Only
            clear
            echo "=== Find Emails ==="
            get_domain
            get_limit
            ask_save
            
            echo ""
            echo "Searching for email addresses related to $domain..."
            echo ""
            
            source venv/bin/activate
            python theHarvester.py -d "$domain" -b hackertarget,threatminer,urlscan -l "$limit" $save_flag
            
            echo ""
            echo "Search complete! Press Enter to continue..."
            read
            ;;
            
        5)
            # Custom Search
            clear
            echo "=== Custom Search ==="
            echo ""
            echo "Available FREE sources (no API key needed):"
            echo "  - crtsh: Certificate transparency logs"
            echo "  - hackertarget: Network intelligence"
            echo "  - rapiddns: DNS records"
            echo "  - urlscan: URL scanner"
            echo "  - certspotter: Certificate monitoring"
            echo "  - threatminer: Threat intelligence"
            echo "  - otx: AlienVault threat exchange"
            echo "  - duckduckgo: Search engine"
            echo ""
            
            get_domain
            get_limit
            
            echo ""
            echo "Enter sources separated by commas (example: crtsh,hackertarget,rapiddns)"
            echo -n "Sources: "
            read sources
            
            if [ -z "$sources" ]; then
                sources="crtsh,hackertarget"
            fi
            
            ask_save
            
            echo ""
            echo "Starting custom search on $domain with sources: $sources"
            echo ""
            
            source venv/bin/activate
            python theHarvester.py -d "$domain" -b "$sources" -l "$limit" $save_flag
            
            echo ""
            echo "Search complete! Press Enter to continue..."
            read
            ;;
            
        6)
            # Help
            clear
            echo "=== theHarvester Help ==="
            echo ""
            echo "What is theHarvester?"
            echo "  A tool for gathering information about domains, companies,"
            echo "  and organizations using publicly available sources (OSINT)."
            echo ""
            echo "What can it find?"
            echo "  - Subdomains (dev.example.com, mail.example.com, etc.)"
            echo "  - Email addresses"
            echo "  - IP addresses"
            echo "  - URLs and web assets"
            echo "  - Network information (ASNs)"
            echo ""
            echo "How to use:"
            echo "  1. Choose a search type from the menu"
            echo "  2. Enter the domain you want to investigate"
            echo "  3. Wait for results"
            echo "  4. Optionally save results to a file"
            echo ""
            echo "Tips:"
            echo "  - Start with 'Quick Search' for fast results"
            echo "  - Use 'Deep Search' for comprehensive information"
            echo "  - Always save important results to a file"
            echo "  - Be patient - deep searches can take a few minutes"
            echo ""
            echo "Legal Notice:"
            echo "  Only use this tool on domains you own or have"
            echo "  permission to investigate. This tool gathers publicly"
            echo "  available information only."
            echo ""
            echo "Press Enter to return to menu..."
            read
            ;;
            
        7)
            # Exit
            echo ""
            echo "Thank you for using theHarvester!"
            echo "Goodbye!"
            exit 0
            ;;
            
        *)
            echo ""
            echo "Invalid option. Please choose 1-7."
            sleep 2
            ;;
    esac
    
    clear
done

