# 🚀 How to Use theHarvester - No Coding Required!

## Two Easy Ways to Use This Tool:

---

## ✨ Option 1: Graphical Interface (EASIEST - Recommended for Beginners)

### How to Start:
**Just double-click the file: `START_HERE_GUI.command`**

### What You'll See:
A nice window with buttons and text boxes!

### Steps:
1. **Enter the domain** you want to search (e.g., `tesla.com`, `google.com`)
2. **Choose a search type** from the dropdown:
   - Quick Search → Fast, good for getting started
   - Deep Search → More detailed, takes longer
   - Subdomains Only → Just find subdomains
   - Email Search → Focus on emails
   - Custom Sources → Advanced (choose your own sources)
3. **Select how many results** you want (50, 100, or 500)
4. **Check "Save to file"** if you want to keep the results
5. **Click "Start Search"** and wait!

### Features:
- ✅ Visual progress bar
- ✅ Real-time results display
- ✅ Save results automatically
- ✅ Built-in help button
- ✅ Clean, easy interface

---

## 📋 Option 2: Menu Interface (Terminal-Based)

### How to Start:
**Double-click the file: `START_HERE_MENU.command`**

### What You'll See:
A text menu with numbered options

### Steps:
1. Choose a number (1-7) from the menu
2. Follow the prompts
3. Enter the domain when asked
4. Get results!

### Menu Options:
1. **Quick Search** - Fast results from free sources
2. **Deep Search** - Comprehensive search (takes longer)
3. **Find Subdomains Only** - Just search for subdomains
4. **Find Emails Only** - Focus on email addresses
5. **Custom Search** - Choose your own sources
6. **Help** - Learn about the tool
7. **Exit** - Close the program

---

## 📊 What Will You Get?

The tool will find:
- 🌐 **Subdomains** (like mail.company.com, dev.company.com)
- 📧 **Email addresses** associated with the domain
- 🔢 **IP addresses** where websites are hosted
- 🔗 **URLs** and web pages
- 📡 **Network information** (ASNs)

---

## 💾 Where Are Results Saved?

If you choose to save results, you'll get:
- A **JSON file** (for computers to read)
- An **XML file** (for importing into other tools)

Files are saved in the same folder where you ran the tool.

---

## ⏱️ How Long Does It Take?

- **Quick Search**: 30 seconds - 2 minutes
- **Deep Search**: 3-10 minutes
- **Depends on**: How many results you request and the domain size

---

## 💡 Tips for Beginners:

1. **Start Small**: Begin with Quick Search and 50-100 results
2. **Be Patient**: Some searches take time, don't close the window!
3. **Save Everything**: Always save results so you can review them later
4. **Legal Use Only**: Only search domains you own or have permission to investigate
5. **Test First**: Try searching "tesla.com" or "example.com" to see how it works

---

## ⚠️ Troubleshooting:

### "Nothing happens when I double-click"
- Right-click the file → Open With → Terminal (or Terminal.app)

### "Permission denied"
Open Terminal and run:
```bash
cd "/Users/nathan/Desktop/Code/OSINT things"
chmod +x START_HERE_GUI.command
chmod +x START_HERE_MENU.command
```

### "No results found"
- This is normal for some domains
- Try a different search type (Deep Search)
- Some domains have no public information

### GUI won't open
- Make sure Python is installed
- Try the Menu version instead (START_HERE_MENU.command)

---

## 🎯 Example Searches to Try:

### For Learning:
- `tesla.com` - Large company with lots of public data
- `github.com` - Tech company, many subdomains
- `reddit.com` - Popular website

### Your Own:
- Your company domain
- A domain you own
- A domain you have permission to investigate

---

## 📖 What is OSINT?

**OSINT** = Open Source Intelligence

This means gathering information that's **publicly available** on the internet. This tool doesn't hack or break into anything - it only finds information that's already public!

Think of it like:
- Looking in a phone book (finding email addresses)
- Checking public records (certificate logs)
- Reading public websites (URLs and content)

---

## ⚖️ Legal & Ethical Use:

✅ **DO:**
- Search domains you own
- Search with permission
- Use for security research on your own systems
- Use for learning

❌ **DON'T:**
- Search without permission
- Use for illegal purposes
- Harass or stalk people
- Violate terms of service

---

## 🆘 Need More Help?

1. Click the **"Help"** button in the GUI
2. Choose option **6** in the Menu for help
3. Read the original documentation: `README.md` in the `theharvester-kali-master` folder

---

## 🎉 You're Ready!

**Just double-click `START_HERE_GUI.command` and start exploring!**

No coding knowledge needed. The interface guides you through everything!

