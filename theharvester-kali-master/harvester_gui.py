#!/usr/bin/env python3
"""
theHarvester GUI - Easy graphical interface for OSINT gathering
No coding experience required!
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import subprocess
import threading
import os
from datetime import datetime

class HarvesterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("theHarvester - Easy OSINT Tool")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # Get the directory where the script is located
        self.script_dir = os.path.dirname(os.path.abspath(__file__))
        self.running = False
        
        self.setup_ui()
        
    def setup_ui(self):
        # Title
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=80)
        title_frame.pack(fill=tk.X, padx=0, pady=0)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame, 
            text="theHarvester - OSINT Intelligence Gathering",
            font=("Arial", 18, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack(pady=25)
        
        # Main container
        main_frame = tk.Frame(self.root, padx=20, pady=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Input Section
        input_frame = tk.LabelFrame(main_frame, text="Search Settings", font=("Arial", 12, "bold"), padx=15, pady=15)
        input_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Domain input
        tk.Label(input_frame, text="Target Domain:", font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.domain_entry = tk.Entry(input_frame, width=40, font=("Arial", 10))
        self.domain_entry.grid(row=0, column=1, padx=10, pady=5, sticky=tk.W)
        self.domain_entry.insert(0, "example.com")
        
        # Search type
        tk.Label(input_frame, text="Search Type:", font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.search_type = ttk.Combobox(
            input_frame, 
            values=[
                "Quick Search (Fast, basic results)",
                "Deep Search (Comprehensive, slower)",
                "Subdomains Only",
                "Email Search",
                "Custom Sources"
            ],
            width=37,
            state="readonly",
            font=("Arial", 10)
        )
        self.search_type.current(0)
        self.search_type.grid(row=1, column=1, padx=10, pady=5, sticky=tk.W)
        self.search_type.bind("<<ComboboxSelected>>", self.on_search_type_change)
        
        # Result limit
        tk.Label(input_frame, text="Result Limit:", font=("Arial", 10)).grid(row=2, column=0, sticky=tk.W, pady=5)
        limit_frame = tk.Frame(input_frame)
        limit_frame.grid(row=2, column=1, padx=10, pady=5, sticky=tk.W)
        
        self.limit_var = tk.StringVar(value="100")
        for text, val in [("50 (Fast)", "50"), ("100 (Recommended)", "100"), ("500 (Thorough)", "500")]:
            tk.Radiobutton(limit_frame, text=text, variable=self.limit_var, value=val, font=("Arial", 9)).pack(side=tk.LEFT, padx=5)
        
        # Custom sources (hidden by default)
        self.sources_label = tk.Label(input_frame, text="Custom Sources:", font=("Arial", 10))
        self.sources_entry = tk.Entry(input_frame, width=40, font=("Arial", 10))
        self.sources_entry.insert(0, "crtsh,hackertarget,rapiddns")
        
        # Save results
        tk.Label(input_frame, text="Save Results:", font=("Arial", 10)).grid(row=4, column=0, sticky=tk.W, pady=5)
        save_frame = tk.Frame(input_frame)
        save_frame.grid(row=4, column=1, padx=10, pady=5, sticky=tk.W)
        
        self.save_var = tk.BooleanVar(value=True)
        tk.Checkbutton(save_frame, text="Save to file", variable=self.save_var, font=("Arial", 9)).pack(side=tk.LEFT)
        
        self.filename_entry = tk.Entry(save_frame, width=25, font=("Arial", 9))
        self.filename_entry.insert(0, f"results_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
        self.filename_entry.pack(side=tk.LEFT, padx=10)
        
        # Control buttons
        button_frame = tk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=10)
        
        self.start_button = tk.Button(
            button_frame, 
            text="Start Search", 
            command=self.start_search,
            bg="#27ae60",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10,
            cursor="hand2"
        )
        self.start_button.pack(side=tk.LEFT, padx=5)
        
        self.stop_button = tk.Button(
            button_frame, 
            text="Stop", 
            command=self.stop_search,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10,
            state=tk.DISABLED,
            cursor="hand2"
        )
        self.stop_button.pack(side=tk.LEFT, padx=5)
        
        clear_button = tk.Button(
            button_frame, 
            text="Clear Output", 
            command=self.clear_output,
            bg="#3498db",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10,
            cursor="hand2"
        )
        clear_button.pack(side=tk.LEFT, padx=5)
        
        help_button = tk.Button(
            button_frame, 
            text="Help", 
            command=self.show_help,
            bg="#95a5a6",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10,
            cursor="hand2"
        )
        help_button.pack(side=tk.RIGHT, padx=5)
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.pack(fill=tk.X, pady=(0, 10))
        
        # Output area
        output_frame = tk.LabelFrame(main_frame, text="Results", font=("Arial", 12, "bold"), padx=10, pady=10)
        output_frame.pack(fill=tk.BOTH, expand=True)
        
        self.output_text = scrolledtext.ScrolledText(
            output_frame, 
            wrap=tk.WORD, 
            width=100, 
            height=20,
            font=("Courier", 10),
            bg="#ecf0f1"
        )
        self.output_text.pack(fill=tk.BOTH, expand=True)
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready to search")
        status_bar = tk.Label(
            self.root, 
            textvariable=self.status_var, 
            relief=tk.SUNKEN, 
            anchor=tk.W,
            font=("Arial", 9),
            bg="#bdc3c7",
            padx=5,
            pady=3
        )
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    def on_search_type_change(self, event=None):
        """Show/hide custom sources based on search type"""
        if "Custom" in self.search_type.get():
            self.sources_label.grid(row=3, column=0, sticky=tk.W, pady=5)
            self.sources_entry.grid(row=3, column=1, padx=10, pady=5, sticky=tk.W)
        else:
            self.sources_label.grid_remove()
            self.sources_entry.grid_remove()
    
    def clear_output(self):
        """Clear the output text area"""
        self.output_text.delete(1.0, tk.END)
        
    def show_help(self):
        """Show help dialog"""
        help_text = """theHarvester - OSINT Intelligence Tool

What does it do?
• Finds subdomains (mail.company.com, dev.company.com, etc.)
• Discovers email addresses
• Identifies IP addresses and network information
• Locates URLs and web assets

How to use:
1. Enter the target domain (e.g., tesla.com)
2. Choose a search type
3. Select result limit
4. Click 'Start Search'

Search Types:
• Quick Search: Fast results from reliable sources
• Deep Search: Comprehensive search using multiple sources
• Subdomains Only: Focus on finding subdomains
• Email Search: Focus on finding email addresses
• Custom Sources: Choose your own data sources

Tips:
• Start with Quick Search for fast results
• Use Deep Search when you need thorough information
• Always save results if you plan to analyze them later
• Be patient - searches can take a few minutes

Legal Notice:
Only use this tool on domains you own or have permission 
to investigate. This tool only gathers publicly available 
information (OSINT).

Free Sources Used:
• crtsh - Certificate transparency logs
• hackertarget - Network intelligence
• rapiddns - DNS records
• urlscan - URL scanner
• certspotter - Certificate monitoring
• threatminer - Threat intelligence
• otx - AlienVault threat data
• duckduckgo - Search engine
"""
        messagebox.showinfo("Help - theHarvester", help_text)
        
    def log(self, message):
        """Add message to output"""
        self.output_text.insert(tk.END, message + "\n")
        self.output_text.see(tk.END)
        self.root.update()
        
    def get_sources_for_search_type(self):
        """Return sources based on search type"""
        search_type = self.search_type.get()
        
        if "Quick" in search_type:
            return "crtsh,hackertarget,rapiddns"
        elif "Deep" in search_type:
            return "crtsh,hackertarget,otx,rapiddns,urlscan,certspotter,threatminer,duckduckgo"
        elif "Subdomains" in search_type:
            return "crtsh,rapiddns,certspotter"
        elif "Email" in search_type:
            return "hackertarget,threatminer,urlscan"
        elif "Custom" in search_type:
            return self.sources_entry.get().strip()
        else:
            return "crtsh,hackertarget"
            
    def start_search(self):
        """Start the search in a separate thread"""
        domain = self.domain_entry.get().strip()
        
        if not domain:
            messagebox.showerror("Error", "Please enter a domain to search!")
            return
            
        # Update UI
        self.start_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.progress.start()
        self.running = True
        self.status_var.set(f"Searching {domain}...")
        
        # Run search in thread
        thread = threading.Thread(target=self.run_search, args=(domain,))
        thread.daemon = True
        thread.start()
        
    def stop_search(self):
        """Stop the current search"""
        self.running = False
        self.status_var.set("Search stopped by user")
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.progress.stop()
        
    def run_search(self, domain):
        """Run theHarvester command"""
        try:
            sources = self.get_sources_for_search_type()
            limit = self.limit_var.get()
            
            # Build command
            cmd = [
                os.path.join(self.script_dir, "venv", "bin", "python"),
                os.path.join(self.script_dir, "theHarvester.py"),
                "-d", domain,
                "-b", sources,
                "-l", limit,
                "-q"  # Quiet mode (suppress API warnings)
            ]
            
            # Add save flag if enabled
            if self.save_var.get():
                filename = self.filename_entry.get().strip()
                if filename:
                    cmd.extend(["-f", filename])
                    self.log(f"Results will be saved to: {filename}.json and {filename}.xml\n")
            
            self.log(f"Starting search on: {domain}")
            self.log(f"Using sources: {sources}")
            self.log(f"Result limit: {limit}")
            self.log("=" * 70 + "\n")
            
            # Run command
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                cwd=self.script_dir
            )
            
            # Stream output
            for line in process.stdout:
                if not self.running:
                    process.terminate()
                    break
                self.log(line.rstrip())
                
            process.wait()
            
            if self.running:
                self.log("\n" + "=" * 70)
                self.log("Search completed!")
                self.status_var.set("Search completed successfully")
                messagebox.showinfo("Success", f"Search completed!\n\nResults displayed below.")
            
        except Exception as e:
            self.log(f"\nError: {str(e)}")
            self.status_var.set("Error occurred")
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
            
        finally:
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.progress.stop()
            self.running = False

def main():
    root = tk.Tk()
    app = HarvesterGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()

