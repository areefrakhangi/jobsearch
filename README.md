I want to build a Python GUI application that searches LinkedIn for job postings. Here are all the requirements:

## Core Requirements:
1. Build a GUI using tkinter that opens LinkedIn in Google Chrome (Windows 11)
2. User enters a job designation and the app opens LinkedIn with filtered search results
3. Use a large RED button to launch the search
4. User must be already logged into LinkedIn in Chrome

Additional features are coming.
For your own situation just open up the python file and change information as per your own requirements
===============================================================================================

Here's the complete final prompt that you can save and use next time to generate a similar program:

---

## COMPLETE FINAL PROMPT FOR LINKEDIN JOB SEARCH TOOL

```
I want to build a Python GUI application that searches LinkedIn for job postings. Here are all the requirements:

## Core Requirements:
1. Build a GUI using tkinter that opens LinkedIn in Google Chrome (Windows 11)
2. User enters a job designation and the app opens LinkedIn with filtered search results
3. Use a large RED button to launch the search
4. User must be already logged into LinkedIn in Chrome

## Designations (Pre-populated with categories):

### 🏗️ Core IT Infrastructure & Architecture
- Senior IT Infrastructure Engineer
- Lead Infrastructure Engineer
- IT Infrastructure Architect
- Solutions Architect - Infrastructure
- Senior Systems Architect
- Systems Engineering Manager
- Enterprise Infrastructure Architect
- Head of IT Infrastructure

### ☁️ Cloud & Modern DevOps Operations
- Senior Cloud Infrastructure Engineer
- Cloud Solutions Architect
- AWS Infrastructure Engineer
- DevOps & Cloud Infrastructure Engineer
- Site Reliability Engineer (SRE) - Infrastructure Focus
- Cloud Security Architect

### 🏢 Datacenter & Enterprise Operations
- Datacenter Operations Manager
- Senior Datacenter Engineer
- Director of IT Operations
- Enterprise Infrastructure Manager
- Infrastructure Delivery Lead
- Business Continuity & Disaster Recovery (BCDR) Manager

### 🔒 Cybersecurity & Network Security
- Senior Cybersecurity Engineer
- Security Operations Center (SOC) Manager
- Infrastructure Security Architect
- Information Security Manager
- Network & Security Engineer
- Cybersecurity Operations Lead

### ⚓ Specialized & Domain-Specific Leadership
- Maritime IT Operations Manager
- Global IT Infrastructure Lead
- Technical Delivery Manager - IT Operations

## Locations (Grouped by region):

### 🌍 Europe
United Kingdom, Germany, France, Netherlands, Switzerland, Sweden, Norway, Denmark, Finland, Belgium, Austria, Ireland, Spain, Italy, Portugal, Poland, Czech Republic, Luxembourg, Greece, Hungary, Romania, Croatia

### 🕌 Middle East
United Arab Emirates, Saudi Arabia, Qatar, Kuwait, Bahrain, Oman, Jordan, Lebanon, Israel, Egypt, Turkey, Cyprus

### 🌏 Asia Pacific
Singapore, Japan, South Korea, China, India, Australia, New Zealand, Malaysia, Thailand, Vietnam, Indonesia, Philippines, Taiwan, Hong Kong

### 🌎 North America
United States, Canada, Mexico

### 🌍 Africa
South Africa, Nigeria, Kenya, Egypt, Morocco, Ghana, Ethiopia, Tanzania, Uganda, Algeria, Tunisia

### 🌏 South America
Brazil, Argentina, Chile, Colombia, Peru, Venezuela, Uruguay, Paraguay, Ecuador, Bolivia

### 🏢 Remote & Worldwide
Remote, Worldwide, Global

## Additional Filters:
- Experience Level dropdown (Any Level, Internship, Entry Level, Associate, Mid-Senior Level, Director, Executive)
- Job Type dropdown (All Types, Full-time, Part-time, Contract, Temporary, Internship, Volunteer)
- Remote jobs only checkbox

## UI Features:
1. Category buttons for quick designation selection (opens popup with searchable list)
2. Region buttons for quick location selection (opens popup with countries in that region)
3. Tree view showing all designations organized by category (double-click to select)
4. Tree view showing all locations organized by region (double-click to select)
5. Combobox with autocomplete for both designations and locations
6. URL preview that updates in real-time as selections change
7. Status bar showing current action
8. Test Chrome Connection button
9. Large red launch button with hover effect
10. Scrollable main window (800x900 pixels)
11. Note section with important information

## Technical Requirements:
- Use subprocess to launch Chrome directly (not webbrowser module)
- Chrome paths for Windows 11: 
  - C:\Program Files\Google\Chrome\Application\chrome.exe
  - C:\Program Files (x86)\Google\Chrome\Application\chrome.exe
  - C:\Users\{username}\AppData\Local\Google\Chrome\Application\chrome.exe
- Build LinkedIn search URLs with proper parameters:
  - keywords={designation}
  - location={location}
  - f_E={experience_level_code}
  - f_JT={job_type_code}
  - f_WT=2 for remote
- Copy URL to clipboard as backup if Chrome fails
- Use only Python standard library (tkinter, subprocess, urllib, os, sys, json, pathlib)
- No external dependencies required

## LinkedIn URL Parameters Mapping:
Experience Level:
- Internship = 1
- Entry Level = 2
- Associate = 3
- Mid-Senior Level = 4
- Director = 5
- Executive = 6

Job Type:
- Full-time = F
- Part-time = P
- Contract = C
- Temporary = T
- Internship = I
- Volunteer = V

## Error Handling:
- Validate designation is selected before searching
- Check Chrome exists before trying to open
- Show appropriate error messages
- Copy URL to clipboard if Chrome fails to open

## Styling:
- Background color: #f0f2f5
- LinkedIn blue: #0a66c2
- Button red: #dc3545 (hover: #c82333)
- Chrome blue: #4285f4
- Location group green: #34a853
- Use consistent padding and spacing
- Make fonts readable (Arial, sizes 9-20)

The app should have a professional look similar to LinkedIn's design language with clear visual hierarchy.

Generate complete, production-ready Python code with all features working.
```

---

## How to use this prompt next time:

1. **Save this prompt** in a text file called `linkedin_job_search_prompt.txt`

2. **When you want to regenerate the program**, just copy and paste this entire prompt to me (or any AI assistant)

3. **The AI will generate** the complete working Python application with all features

4. **Optional modifications you can add to the prompt:**
   - Add more job categories
   - Add more countries/regions
   - Change the button color
   - Add additional filters (salary, date posted, etc.)
   - Add save/load functionality for searches
   - Add export results to CSV feature

## Example modifications to the prompt:

### To add a new job category:
```
Add a new category "🤖 AI & Machine Learning" with these jobs:
- ML Infrastructure Engineer
- AI Platform Engineer
- MLOps Engineer
```

### To add a new region:
```
Add a new region "🏔️ Nordic Countries" with:
- Sweden, Norway, Denmark, Finland, Iceland
```

### To change button color:
```
Change the launch button to green color (#28a745) instead of red
```

### To add a new filter:
```
Add a "Salary Range" filter with dropdown options:
- $50k-$75k
- $75k-$100k
- $100k-$150k
- $150k+
```

This prompt contains ALL the requirements and specifications from our conversation, so next time you can just paste this and get the exact same application with all the features we built!
