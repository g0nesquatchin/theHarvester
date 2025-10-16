# 🌐 theHarvester Web Interface Guide

## What You'll See When You Start

When you double-click **`START_HERE_GUI.command`**, here's what happens:

### Step 1: Terminal Opens Briefly
```
======================================================================
🌐 theHarvester Web Interface Starting...
======================================================================

📱 Opening in your browser...
🔗 URL: http://localhost:8000

✅ Ready! The browser should open automatically.
📌 If not, open your browser and go to: http://localhost:8000

⚠️  Press CTRL+C to stop the server

======================================================================
```

### Step 2: Your Browser Opens Automatically! 🎉

You'll see a beautiful web page that looks like this:

---

## 🖼️ Web Interface Layout

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│                    🔍 theHarvester                              │
│              OSINT Intelligence Gathering Made Easy             │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ℹ️ What does this tool do?                                     │
│  • Finds subdomains (mail.company.com, dev.company.com, etc.)  │
│  • Discovers email addresses related to the domain             │
│  • Identifies IP addresses and network information             │
│  • Locates URLs and web assets                                 │
│                                                                 │
│  Note: Only use on domains you own or have permission for!     │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Target Domain *                                                │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ example.com                                             │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                 │
│  Search Type *                                                  │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Quick Search - Fast results (1-2 min)              ▼   │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                 │
│  Result Limit                                                   │
│  ○ 50 (Fast)   ● 100 (Recommended)   ○ 500 (Thorough)         │
│                                                                 │
│  ☑ Save results to file                                        │
│                                                                 │
│  Filename (without extension)                                   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ results_20241016_103000                                 │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │ START SEARCH │  │  STOP SEARCH │  │ CLEAR RESULTS│         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Results                                     Status: Ready ✓    │
│                                                                 │
│  ▓▓▓▓▓▓▓▓▓▓▓▓░░░░░░░░░░░░░░░░░░░░░ (Searching...)            │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Starting search on tesla.com...                         │   │
│  │ Sources: crtsh,hackertarget,rapiddns                    │   │
│  │ Limit: 100                                              │   │
│  │                                                         │   │
│  │ [*] Target: tesla.com                                   │   │
│  │ [*] Searching CRTsh...                                  │   │
│  │ [*] Searching Hackertarget...                           │   │
│  │                                                         │   │
│  │ [*] Hosts found: 332                                    │   │
│  │ ---------------------                                    │   │
│  │ ai-api.tesla.com                                        │   │
│  │ auth-stage.tesla.com                                    │   │
│  │ bettertime.tesla.com                                    │   │
│  │ ...                                                     │   │
│  │                                                         │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🎯 How to Use (Step-by-Step)

### For Complete Beginners:

#### 1. **Start the Tool**
   - Find the folder: `OSINT things` on your desktop
   - Double-click: `START_HERE_GUI.command`
   - Wait a few seconds...
   - Your browser opens automatically! 🎊

#### 2. **Fill in the Form**
   
   **Target Domain** (Required)
   - Type the website you want to investigate
   - Example: `tesla.com`, `google.com`, `github.com`
   - **Don't include** `http://` or `www.`
   - **Just the domain**: `example.com`

   **Search Type** (Choose one from dropdown)
   - **Quick Search** ← Start with this! (1-2 minutes)
   - **Deep Search** ← More thorough (5-10 minutes)
   - **Subdomains Only** ← Just find subdomains
   - **Email Search** ← Focus on emails
   - **Custom Sources** ← Advanced users

   **Result Limit** (Click a radio button)
   - **50** - Fast, good for testing
   - **100** - Recommended for most searches ⭐
   - **500** - Very thorough, takes longer

   **Save Results**
   - ✓ Check this box to save results
   - Filename is auto-generated
   - You can change it if you want

#### 3. **Start the Search**
   - Click the big **"START SEARCH"** button
   - Watch the results appear in real-time!
   - Progress bar shows activity

#### 4. **View Results**
   - Results appear in the black box
   - Automatically scrolls to show new discoveries
   - Shows: subdomains, IPs, emails, etc.

#### 5. **When Done**
   - Results are saved to files (if you checked the box)
   - Click **"CLEAR RESULTS"** to start fresh
   - Click **"STOP SEARCH"** to cancel anytime

---

## 🎨 What Each Part Does

### The Header (Purple/Blue Gradient)
```
🔍 theHarvester
OSINT Intelligence Gathering Made Easy
```
- Just the title - looks nice!

### Info Box (Blue Background)
- Explains what the tool does
- Reminds you to use it legally
- Always read this first!

### Search Form (White Background)
- All the options you can set
- Fill these in before starting

### Buttons
- **START SEARCH** (Purple) - Click to begin
- **STOP SEARCH** (Red) - Click to cancel
- **CLEAR RESULTS** (Gray) - Click to erase output

### Progress Bar
- Animated bar shows search is active
- Disappears when done

### Results Box (Dark Background)
- Shows all discoveries
- Updates in real-time
- Scrollable if lots of results

### Status Badge (Top Right)
- **Ready** (Green) - Waiting to start
- **Searching...** (Yellow) - Search in progress
- **Complete** (Blue) - Finished!
- **Error** (Red) - Something went wrong

---

## 💡 Example Usage

### Example 1: Quick Search on Tesla
```
1. Double-click START_HERE_GUI.command
2. Browser opens
3. Fill in:
   - Domain: tesla.com
   - Type: Quick Search
   - Limit: 100
   - ✓ Save results
4. Click "Start Search"
5. Wait 1-2 minutes
6. See results!
```

**What You'll Find:**
- Subdomains like: mail.tesla.com, dev.tesla.com, api.tesla.com
- IP addresses where Tesla's servers are
- Network information (ASNs)
- Possibly email addresses

### Example 2: Deep Search on Your Company
```
1. Open web interface
2. Fill in:
   - Domain: yourcompany.com
   - Type: Deep Search
   - Limit: 500
   - ✓ Save results
   - Filename: company_audit_2024
3. Click "Start Search"
4. Wait 5-10 minutes (deep search takes longer)
5. Review comprehensive results
```

---

## 🛠️ Troubleshooting

### ❓ Browser Doesn't Open Automatically
**Solution:**
1. Look for the terminal window that opened
2. Find the line: `URL: http://localhost:8000`
3. Manually open your browser
4. Type in address bar: `http://localhost:8000`

### ❓ Nothing Happens When I Click START_HERE_GUI.command
**Solution:**
1. Right-click the file
2. Choose "Open With" → "Terminal"
3. Wait a few seconds
4. Browser should open

### ❓ Page Says "Can't Connect" or "Server Not Found"
**Solution:**
1. Check if the terminal window closed
2. Double-click START_HERE_GUI.command again
3. Wait for "Ready!" message before opening browser
4. Try: http://127.0.0.1:8000 instead

### ❓ Search Takes Forever
**Solution:**
- Deep searches can take 5-10 minutes (normal!)
- Click "STOP SEARCH" if you want to cancel
- Try "Quick Search" instead for faster results

### ❓ No Results Found
**Solution:**
- Some domains have little public information (normal!)
- Try "Deep Search" for more sources
- Verify the domain is correct (no http://, no www.)

### ❓ How Do I Stop the Server?
**Solution:**
1. Find the terminal window
2. Click on it
3. Press: `CTRL + C` (hold Control, then press C)
4. Server stops, browser page won't work anymore

---

## 📊 Understanding Results

### What You'll See:

**Hosts Found:**
```
[*] Hosts found: 332
---------------------
ai-api.tesla.com
auth-stage.tesla.com
...
```
These are **subdomains** - different servers/services for the domain

**IPs Found:**
```
[*] IPs found: 45
-------------------
104.21.17.58
172.67.136.81
...
```
These are **IP addresses** where websites are hosted

**Emails Found:**
```
[*] Emails found: 12
---------------------
contact@example.com
admin@example.com
...
```
These are **email addresses** associated with the domain

**ASNs Found:**
```
[*] ASNS found: 7
--------------------
AS13335
AS16509
...
```
These are **network identifiers** (advanced info)

---

## ✅ Best Practices

### ✓ DO:
- Start with Quick Search (fast, good results)
- Save your results
- Test on well-known domains first (tesla.com, github.com)
- Use on domains you own
- Read the results carefully

### ✗ DON'T:
- Close the browser while searching
- Close the terminal window
- Use on domains you don't have permission for
- Expect instant results (be patient!)
- Run multiple searches at once

---

## 🎉 Tips for Success

1. **First Time?** Try searching `tesla.com` - it has lots of public data!

2. **Saving Results?** Always check the save box - you can review later!

3. **Multiple Searches?** Wait for one to finish before starting another

4. **Reading Results?** Scroll through the results box - lots of discoveries!

5. **Stopped Working?** Just double-click START_HERE_GUI.command again!

---

## 🔒 Privacy & Security

- ✅ This tool only searches **PUBLIC** information
- ✅ It's like using Google, but smarter
- ✅ Completely legal for authorized use
- ⚠️ Only use on domains you own or have permission for
- ⚠️ Don't use for malicious purposes

---

## 🌟 Summary

**Web Interface = EASIEST Way to Use theHarvester!**

1. **Double-click** `START_HERE_GUI.command`
2. **Browser opens** with a beautiful form
3. **Fill in** domain name
4. **Click** "Start Search"
5. **Watch** results appear!

### No coding. No commands. Just point and click! 🎯

---

## 📞 Quick Reference

| Action | How To Do It |
|--------|--------------|
| Start tool | Double-click `START_HERE_GUI.command` |
| Enter domain | Type in "Target Domain" box |
| Choose search type | Select from dropdown menu |
| Start search | Click purple "START SEARCH" button |
| Stop search | Click red "STOP SEARCH" button |
| Clear screen | Click "CLEAR RESULTS" button |
| Save results | Check the "Save results to file" box |
| Stop server | Press CTRL+C in terminal window |

---

## 🎊 Ready to Start!

You now know everything you need!

Just **double-click `START_HERE_GUI.command`** and start exploring! 🚀

Happy OSINT gathering! 🔍✨

