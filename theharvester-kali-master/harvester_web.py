#!/usr/bin/env python3
"""
theHarvester Web Interface
Opens in your browser for easy OSINT gathering!
"""

from fastapi import FastAPI, Request, BackgroundTasks
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
import subprocess
import os
import json
from datetime import datetime
import uvicorn
import asyncio

app = FastAPI(title="theHarvester Web Interface")

# Store for active searches
active_searches = {}

# Get script directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

@app.get("/", response_class=HTMLResponse)
async def home():
    """Serve the main web interface"""
    html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>theHarvester - OSINT Tool</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1000px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .header p {
            font-size: 1.1em;
            opacity: 0.9;
        }
        
        .content {
            padding: 40px;
        }
        
        .form-group {
            margin-bottom: 25px;
        }
        
        .form-group label {
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
            color: #2c3e50;
            font-size: 1.1em;
        }
        
        .form-group input,
        .form-group select {
            width: 100%;
            padding: 12px 15px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 1em;
            transition: border-color 0.3s;
        }
        
        .form-group input:focus,
        .form-group select:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .radio-group {
            display: flex;
            gap: 20px;
            flex-wrap: wrap;
        }
        
        .radio-group label {
            display: flex;
            align-items: center;
            font-weight: normal;
            cursor: pointer;
        }
        
        .radio-group input[type="radio"] {
            width: auto;
            margin-right: 8px;
        }
        
        .checkbox-group {
            display: flex;
            align-items: center;
        }
        
        .checkbox-group input[type="checkbox"] {
            width: auto;
            margin-right: 10px;
        }
        
        .button-group {
            display: flex;
            gap: 15px;
            margin-top: 30px;
        }
        
        .btn {
            padding: 15px 30px;
            border: none;
            border-radius: 8px;
            font-size: 1.1em;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        .btn-primary {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            flex: 1;
        }
        
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(102, 126, 234, 0.4);
        }
        
        .btn-primary:disabled {
            background: #ccc;
            cursor: not-allowed;
            transform: none;
        }
        
        .btn-secondary {
            background: #e74c3c;
            color: white;
            flex: 1;
        }
        
        .btn-secondary:hover {
            background: #c0392b;
            transform: translateY(-2px);
        }
        
        .btn-clear {
            background: #95a5a6;
            color: white;
        }
        
        .btn-clear:hover {
            background: #7f8c8d;
        }
        
        .results-container {
            margin-top: 40px;
            border-top: 3px solid #e0e0e0;
            padding-top: 30px;
        }
        
        .results-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
        }
        
        .results-header h2 {
            color: #2c3e50;
        }
        
        .status {
            padding: 10px 20px;
            border-radius: 20px;
            font-weight: 600;
            font-size: 0.9em;
        }
        
        .status.ready {
            background: #d4edda;
            color: #155724;
        }
        
        .status.searching {
            background: #fff3cd;
            color: #856404;
        }
        
        .status.complete {
            background: #d1ecf1;
            color: #0c5460;
        }
        
        .status.error {
            background: #f8d7da;
            color: #721c24;
        }
        
        .progress-bar {
            width: 100%;
            height: 6px;
            background: #e0e0e0;
            border-radius: 3px;
            overflow: hidden;
            margin-bottom: 20px;
            display: none;
        }
        
        .progress-bar.active {
            display: block;
        }
        
        .progress-bar-fill {
            height: 100%;
            background: linear-gradient(90deg, #667eea, #764ba2, #667eea);
            background-size: 200% 100%;
            animation: progress 1.5s ease-in-out infinite;
        }
        
        @keyframes progress {
            0% { background-position: 200% 0; }
            100% { background-position: -200% 0; }
        }
        
        .output {
            background: #1e1e1e;
            color: #d4d4d4;
            padding: 20px;
            border-radius: 8px;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
            max-height: 500px;
            overflow-y: auto;
            line-height: 1.6;
            white-space: pre-wrap;
        }
        
        .output::-webkit-scrollbar {
            width: 10px;
        }
        
        .output::-webkit-scrollbar-track {
            background: #2d2d2d;
        }
        
        .output::-webkit-scrollbar-thumb {
            background: #667eea;
            border-radius: 5px;
        }
        
        .info-box {
            background: #e8f4f8;
            border-left: 4px solid #3498db;
            padding: 15px;
            border-radius: 4px;
            margin-bottom: 20px;
        }
        
        .info-box h3 {
            color: #2c3e50;
            margin-bottom: 10px;
        }
        
        .info-box ul {
            margin-left: 20px;
            color: #34495e;
        }
        
        .hidden {
            display: none;
        }
        
        @media (max-width: 768px) {
            .button-group {
                flex-direction: column;
            }
            
            .radio-group {
                flex-direction: column;
            }
            
            .header h1 {
                font-size: 1.8em;
            }
            
            .content {
                padding: 20px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔍 theHarvester</h1>
            <p>OSINT Intelligence Gathering Made Easy</p>
        </div>
        
        <div class="content">
            <div class="info-box">
                <h3>What does this tool do?</h3>
                <ul>
                    <li>Finds subdomains (mail.company.com, dev.company.com, etc.)</li>
                    <li>Discovers email addresses related to the domain</li>
                    <li>Identifies IP addresses and network information</li>
                    <li>Locates URLs and web assets</li>
                </ul>
                <p><strong>Note:</strong> Only use on domains you own or have permission to investigate!</p>
            </div>
            
            <form id="searchForm">
                <div class="form-group">
                    <label for="domain">Target Domain *</label>
                    <input type="text" id="domain" name="domain" placeholder="example.com" required>
                </div>
                
                <div class="form-group">
                    <label for="searchType">Search Type *</label>
                    <select id="searchType" name="searchType" required>
                        <option value="quick">Quick Search - Fast results (1-2 min)</option>
                        <option value="deep">Deep Search - Comprehensive (5-10 min)</option>
                        <option value="subdomains">Subdomains Only</option>
                        <option value="emails">Email Search</option>
                        <option value="custom">Custom Sources</option>
                    </select>
                </div>
                
                <div class="form-group hidden" id="customSourcesGroup">
                    <label for="customSources">Custom Sources (comma-separated)</label>
                    <input type="text" id="customSources" name="customSources" 
                           placeholder="crtsh,hackertarget,rapiddns">
                </div>
                
                <div class="form-group">
                    <label>Result Limit</label>
                    <div class="radio-group">
                        <label>
                            <input type="radio" name="limit" value="50"> 50 (Fast)
                        </label>
                        <label>
                            <input type="radio" name="limit" value="100" checked> 100 (Recommended)
                        </label>
                        <label>
                            <input type="radio" name="limit" value="500"> 500 (Thorough)
                        </label>
                    </div>
                </div>
                
                <div class="form-group">
                    <div class="checkbox-group">
                        <input type="checkbox" id="saveResults" name="saveResults" checked>
                        <label for="saveResults">Save results to file</label>
                    </div>
                </div>
                
                <div class="form-group" id="filenameGroup">
                    <label for="filename">Filename (without extension)</label>
                    <input type="text" id="filename" name="filename" placeholder="results_20241016">
                </div>
                
                <div class="button-group">
                    <button type="submit" class="btn btn-primary" id="startBtn">
                        Start Search
                    </button>
                    <button type="button" class="btn btn-secondary" id="stopBtn" disabled>
                        Stop Search
                    </button>
                    <button type="button" class="btn btn-clear" id="clearBtn">
                        Clear Results
                    </button>
                </div>
            </form>
            
            <div class="results-container">
                <div class="results-header">
                    <h2>Results</h2>
                    <span class="status ready" id="status">Ready</span>
                </div>
                
                <div class="progress-bar" id="progressBar">
                    <div class="progress-bar-fill"></div>
                </div>
                
                <div class="output" id="output">Waiting for search to start...</div>
            </div>
        </div>
    </div>
    
    <script>
        const form = document.getElementById('searchForm');
        const output = document.getElementById('output');
        const status = document.getElementById('status');
        const progressBar = document.getElementById('progressBar');
        const startBtn = document.getElementById('startBtn');
        const stopBtn = document.getElementById('stopBtn');
        const clearBtn = document.getElementById('clearBtn');
        const searchTypeSelect = document.getElementById('searchType');
        const customSourcesGroup = document.getElementById('customSourcesGroup');
        const saveCheckbox = document.getElementById('saveResults');
        const filenameGroup = document.getElementById('filenameGroup');
        
        let searchInterval = null;
        let currentSearchId = null;
        
        // Show/hide custom sources
        searchTypeSelect.addEventListener('change', function() {
            if (this.value === 'custom') {
                customSourcesGroup.classList.remove('hidden');
            } else {
                customSourcesGroup.classList.add('hidden');
            }
        });
        
        // Show/hide filename
        saveCheckbox.addEventListener('change', function() {
            if (this.checked) {
                filenameGroup.classList.remove('hidden');
            } else {
                filenameGroup.classList.add('hidden');
            }
        });
        
        // Set default filename
        document.getElementById('filename').value = 'results_' + 
            new Date().toISOString().slice(0,19).replace(/[:-]/g, '').replace('T', '_');
        
        // Clear output
        clearBtn.addEventListener('click', function() {
            output.textContent = 'Waiting for search to start...';
        });
        
        // Stop search
        stopBtn.addEventListener('click', async function() {
            if (currentSearchId) {
                try {
                    await fetch('/stop/' + currentSearchId, { method: 'POST' });
                    updateStatus('Search stopped by user', 'ready');
                    stopSearch();
                } catch (error) {
                    console.error('Error stopping search:', error);
                }
            }
        });
        
        // Submit form
        form.addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const formData = new FormData(form);
            const data = {
                domain: formData.get('domain'),
                search_type: formData.get('searchType'),
                custom_sources: formData.get('customSources'),
                limit: formData.get('limit'),
                save_results: formData.get('saveResults') === 'on',
                filename: formData.get('filename')
            };
            
            if (!data.domain) {
                alert('Please enter a domain!');
                return;
            }
            
            startSearch();
            
            try {
                const response = await fetch('/search', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(data)
                });
                
                const result = await response.json();
                
                if (result.success) {
                    currentSearchId = result.search_id;
                    updateStatus('Search started...', 'searching');
                    output.textContent = 'Starting search on ' + data.domain + '...\\n\\n';
                    
                    // Start polling for results
                    pollResults(result.search_id);
                } else {
                    updateStatus('Error: ' + result.message, 'error');
                    stopSearch();
                }
            } catch (error) {
                updateStatus('Error starting search', 'error');
                output.textContent = 'Error: ' + error.message;
                stopSearch();
            }
        });
        
        function startSearch() {
            startBtn.disabled = true;
            stopBtn.disabled = false;
            progressBar.classList.add('active');
        }
        
        function stopSearch() {
            startBtn.disabled = false;
            stopBtn.disabled = true;
            progressBar.classList.remove('active');
            if (searchInterval) {
                clearInterval(searchInterval);
                searchInterval = null;
            }
            currentSearchId = null;
        }
        
        function updateStatus(message, type) {
            status.textContent = message;
            status.className = 'status ' + type;
        }
        
        async function pollResults(searchId) {
            searchInterval = setInterval(async () => {
                try {
                    const response = await fetch('/results/' + searchId);
                    const data = await response.json();
                    
                    if (data.output) {
                        output.textContent = data.output;
                        // Scroll to bottom
                        output.scrollTop = output.scrollHeight;
                    }
                    
                    if (data.status === 'completed') {
                        updateStatus('Search completed!', 'complete');
                        stopSearch();
                    } else if (data.status === 'error') {
                        updateStatus('Error occurred', 'error');
                        stopSearch();
                    } else if (data.status === 'running') {
                        updateStatus('Searching... (' + data.elapsed + 's)', 'searching');
                    }
                } catch (error) {
                    console.error('Error polling results:', error);
                }
            }, 1000); // Poll every second
        }
    </script>
</body>
</html>
    """
    return HTMLResponse(content=html_content)

def get_sources_for_type(search_type, custom_sources=None):
    """Get sources based on search type"""
    if search_type == "quick":
        return "crtsh,hackertarget,rapiddns"
    elif search_type == "deep":
        return "crtsh,hackertarget,otx,rapiddns,urlscan,certspotter,threatminer,duckduckgo"
    elif search_type == "subdomains":
        return "crtsh,rapiddns,certspotter"
    elif search_type == "emails":
        return "hackertarget,threatminer,urlscan"
    elif search_type == "custom" and custom_sources:
        return custom_sources
    else:
        return "crtsh,hackertarget"

@app.post("/search")
async def start_search(request: Request, background_tasks: BackgroundTasks):
    """Start a new search"""
    data = await request.json()
    
    domain = data.get('domain', '').strip()
    search_type = data.get('search_type', 'quick')
    custom_sources = data.get('custom_sources', '')
    limit = data.get('limit', '100')
    save_results = data.get('save_results', True)
    filename = data.get('filename', f'results_{datetime.now().strftime("%Y%m%d_%H%M%S")}')
    
    if not domain:
        return JSONResponse({"success": False, "message": "Domain is required"})
    
    # Generate search ID
    search_id = f"{domain}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    # Get sources
    sources = get_sources_for_type(search_type, custom_sources)
    
    # Build command
    cmd = [
        os.path.join(SCRIPT_DIR, "venv", "bin", "python"),
        os.path.join(SCRIPT_DIR, "theHarvester.py"),
        "-d", domain,
        "-b", sources,
        "-l", str(limit),
        "-q"
    ]
    
    if save_results and filename:
        cmd.extend(["-f", filename])
    
    # Initialize search tracking
    active_searches[search_id] = {
        "status": "starting",
        "output": f"Starting search on {domain}...\nSources: {sources}\nLimit: {limit}\n\n",
        "process": None,
        "start_time": datetime.now()
    }
    
    # Start search in background
    background_tasks.add_task(run_search, search_id, cmd)
    
    return JSONResponse({
        "success": True,
        "search_id": search_id,
        "message": "Search started"
    })

async def run_search(search_id, cmd):
    """Run the harvester command"""
    try:
        active_searches[search_id]["status"] = "running"
        
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            cwd=SCRIPT_DIR
        )
        
        active_searches[search_id]["process"] = process
        
        # Read output line by line
        for line in process.stdout:
            active_searches[search_id]["output"] += line
        
        process.wait()
        
        if process.returncode == 0:
            active_searches[search_id]["status"] = "completed"
            active_searches[search_id]["output"] += "\n\n=== Search Completed Successfully ==="
        else:
            active_searches[search_id]["status"] = "error"
            active_searches[search_id]["output"] += f"\n\n=== Error: Process exited with code {process.returncode} ==="
            
    except Exception as e:
        active_searches[search_id]["status"] = "error"
        active_searches[search_id]["output"] += f"\n\nError: {str(e)}"

@app.get("/results/{search_id}")
async def get_results(search_id: str):
    """Get results for a search"""
    if search_id not in active_searches:
        return JSONResponse({"success": False, "message": "Search not found"})
    
    search = active_searches[search_id]
    elapsed = int((datetime.now() - search["start_time"]).total_seconds())
    
    return JSONResponse({
        "success": True,
        "search_id": search_id,
        "status": search["status"],
        "output": search["output"],
        "elapsed": elapsed
    })

@app.post("/stop/{search_id}")
async def stop_search(search_id: str):
    """Stop a running search"""
    if search_id in active_searches and active_searches[search_id]["process"]:
        try:
            active_searches[search_id]["process"].terminate()
            active_searches[search_id]["status"] = "stopped"
            active_searches[search_id]["output"] += "\n\n=== Search Stopped by User ==="
            return JSONResponse({"success": True, "message": "Search stopped"})
        except Exception as e:
            return JSONResponse({"success": False, "message": str(e)})
    return JSONResponse({"success": False, "message": "Search not found"})

def main():
    """Start the web server"""
    print("\n" + "="*70)
    print("🌐 theHarvester Web Interface Starting...")
    print("="*70)
    print("\n📱 Opening in your browser...")
    print("🔗 URL: http://localhost:8000")
    print("\n✅ Ready! The browser should open automatically.")
    print("📌 If not, open your browser and go to: http://localhost:8000")
    print("\n⚠️  Press CTRL+C to stop the server\n")
    print("="*70 + "\n")
    
    # Open browser automatically
    import webbrowser
    import threading
    
    def open_browser():
        import time
        time.sleep(1.5)  # Wait for server to start
        webbrowser.open('http://localhost:8000')
    
    threading.Thread(target=open_browser, daemon=True).start()
    
    # Start server
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="warning")

if __name__ == "__main__":
    main()

