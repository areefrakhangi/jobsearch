import tkinter as tk
from tkinter import ttk, messagebox
import urllib.parse
import subprocess
import os
import sys
import json
from pathlib import Path

class LinkedInJobSearch:
    def __init__(self, root):
        self.root = root
        self.root.title("LinkedIn Job Search - Chrome Browser")
        self.root.geometry("800x850")
        self.root.resizable(False, False)
        
        # Load configuration
        self.load_config()
        
        # Chrome path for Windows 11
        self.chrome_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            r"C:\Users\{}\AppData\Local\Google\Chrome\Application\chrome.exe".format(os.getenv('USERNAME')),
        ]
        
        # Designations organized by categories
        self.designation_categories = {
            "🏗️ Core IT Infrastructure & Architecture": [
                "Senior IT Infrastructure Engineer",
                "Lead Infrastructure Engineer",
                "IT Infrastructure Architect",
                "Solutions Architect - Infrastructure",
                "Senior Systems Architect",
                "Systems Engineering Manager",
                "Enterprise Infrastructure Architect",
                "Head of IT Infrastructure"
            ],
            "☁️ Cloud & Modern DevOps Operations": [
                "Senior Cloud Infrastructure Engineer",
                "Cloud Solutions Architect",
                "AWS Infrastructure Engineer",
                "DevOps & Cloud Infrastructure Engineer",
                "Site Reliability Engineer (SRE) - Infrastructure Focus",
                "Cloud Security Architect"
            ],
            "🏢 Datacenter & Enterprise Operations": [
                "Datacenter Operations Manager",
                "Senior Datacenter Engineer",
                "Director of IT Operations",
                "Enterprise Infrastructure Manager",
                "Infrastructure Delivery Lead",
                "Business Continuity & Disaster Recovery (BCDR) Manager"
            ],
            "🔒 Cybersecurity & Network Security": [
                "Senior Cybersecurity Engineer",
                "Security Operations Center (SOC) Manager",
                "Infrastructure Security Architect",
                "Information Security Manager",
                "Network & Security Engineer",
                "Cybersecurity Operations Lead"
            ],
            "⚓ Specialized & Domain-Specific Leadership": [
                "Maritime IT Operations Manager",
                "Global IT Infrastructure Lead",
                "Technical Delivery Manager - IT Operations"
            ]
        }
        
        # Flatten list for combobox values
        self.designation_suggestions = []
        for category, jobs in self.designation_categories.items():
            self.designation_suggestions.extend(jobs)
        
        # Grouped locations by region
        self.location_groups = {
            "🌍 Europe": [
                "United Kingdom", "Germany", "France", "Netherlands", "Switzerland",
                "Sweden", "Norway", "Denmark", "Finland", "Belgium", "Austria",
                "Ireland", "Spain", "Italy", "Portugal", "Poland", "Czech Republic",
                "Luxembourg", "Greece", "Hungary", "Romania", "Croatia"
            ],
            "🕌 Middle East": [
                "United Arab Emirates", "Saudi Arabia", "Qatar", "Kuwait", "Bahrain",
                "Oman", "Jordan", "Lebanon", "Israel", "Egypt", "Turkey", "Cyprus"
            ],
            "🌏 Asia Pacific": [
                "Singapore", "Japan", "South Korea", "China", "India", "Australia",
                "New Zealand", "Malaysia", "Thailand", "Vietnam", "Indonesia",
                "Philippines", "Taiwan", "Hong Kong"
            ],
            "🌎 North America": [
                "United States", "Canada", "Mexico"
            ],
            "🌍 Africa": [
                "South Africa", "Nigeria", "Kenya", "Egypt", "Morocco", "Ghana",
                "Ethiopia", "Tanzania", "Uganda", "Algeria", "Tunisia"
            ],
            "🌏 South America": [
                "Brazil", "Argentina", "Chile", "Colombia", "Peru", "Venezuela",
                "Uruguay", "Paraguay", "Ecuador", "Bolivia"
            ],
            "🏢 Remote & Worldwide": [
                "Remote", "Worldwide", "Global"
            ]
        }
        
        # Flatten location suggestions
        self.location_suggestions = []
        for region, countries in self.location_groups.items():
            self.location_suggestions.extend(countries)
        
        # Set style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        self.bg_color = "#f0f2f5"
        self.primary_color = "#0a66c2"
        self.red_color = "#dc3545"
        self.red_hover = "#c82333"
        self.chrome_color = "#4285f4"
        self.group_color = "#34a853"  # Green for location groups
        
        root.configure(bg=self.bg_color)
        self.setup_ui()
        
        # Bind events
        self.designation_combo.bind('<Return>', lambda e: self.search_linkedin())
        self.location_combo.bind('<Return>', lambda e: self.search_linkedin())
        self.designation_combo.bind('<<ComboboxSelected>>', lambda e: self.update_preview())
        self.location_combo.bind('<<ComboboxSelected>>', lambda e: self.update_preview())
        
        # Setup autocomplete
        self.setup_autocomplete()
        
        # Auto-check Chrome on startup
        self.root.after(500, self.check_chrome_availability)
    
    def load_config(self):
        """Load configuration from file if exists"""
        config_file = Path("config.json")
        if config_file.exists():
            try:
                with open(config_file, 'r') as f:
                    self.config = json.load(f)
            except:
                self.config = {}
        else:
            self.config = {}
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main frame with scrollbar
        main_canvas = tk.Canvas(self.root, bg=self.bg_color, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=main_canvas.yview)
        self.scrollable_frame = tk.Frame(main_canvas, bg=self.bg_color)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: main_canvas.configure(scrollregion=main_canvas.bbox("all"))
        )
        
        main_canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        main_canvas.configure(yscrollcommand=scrollbar.set)
        
        main_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        def on_mousewheel(event):
            main_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        main_canvas.bind("<MouseWheel>", on_mousewheel)
        
        # Main content frame
        main_frame = tk.Frame(self.scrollable_frame, bg=self.bg_color, padx=30, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = tk.Frame(main_frame, bg=self.bg_color)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(header_frame, text="in", 
                               font=('Arial', 28, 'bold'),
                               fg=self.primary_color, bg=self.bg_color)
        title_label.pack(side=tk.LEFT)
        
        title_text = tk.Label(header_frame, text="Infrastructure Job Search", 
                              font=('Arial', 20, 'bold'),
                              fg="#1d2b3e", bg=self.bg_color)
        title_text.pack(side=tk.LEFT, padx=(5, 0))
        
        chrome_indicator = tk.Label(header_frame, text="  (via Google Chrome)", 
                                     font=('Arial', 11), fg=self.chrome_color, bg=self.bg_color)
        chrome_indicator.pack(side=tk.LEFT, padx=(10, 0))
        
        # Description
        desc_label = tk.Label(main_frame, 
                              text="Find IT Infrastructure job opportunities on LinkedIn using Google Chrome",
                              font=('Arial', 11), fg="#5e6f8d", bg=self.bg_color)
        desc_label.pack(anchor='w', pady=(0, 15))
        
        # Designation Category buttons (existing)
        category_frame = tk.Frame(main_frame, bg=self.bg_color)
        category_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(category_frame, text="Quick Select Designation Category:", 
                 font=('Arial', 11, 'bold'), fg="#1d2b3e", bg=self.bg_color).pack(anchor='w', pady=(0, 5))
        
        categories = list(self.designation_categories.keys())
        button_row1 = tk.Frame(category_frame, bg=self.bg_color)
        button_row1.pack(fill=tk.X, pady=5)
        button_row2 = tk.Frame(category_frame, bg=self.bg_color)
        button_row2.pack(fill=tk.X, pady=5)
        
        for i, category in enumerate(categories):
            parent = button_row1 if i < 3 else button_row2
            btn = tk.Button(parent, text=category,
                           command=lambda cat=category: self.select_designation_category(cat),
                           bg="#e4e6eb", fg="#1d2b3e", font=('Arial', 9),
                           padx=10, pady=5, relief=tk.FLAT, cursor="hand2", wraplength=200)
            btn.pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#d0d2d6"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#e4e6eb"))
        
        # Location Category buttons (NEW!)
        location_cat_frame = tk.Frame(main_frame, bg=self.bg_color)
        location_cat_frame.pack(fill=tk.X, pady=15)
        
        tk.Label(location_cat_frame, text="📍 Quick Select Location Region:", 
                 font=('Arial', 11, 'bold'), fg=self.group_color, bg=self.bg_color).pack(anchor='w', pady=(0, 5))
        
        # Create buttons for location groups
        location_groups = list(self.location_groups.keys())
        loc_button_row1 = tk.Frame(location_cat_frame, bg=self.bg_color)
        loc_button_row1.pack(fill=tk.X, pady=5)
        loc_button_row2 = tk.Frame(location_cat_frame, bg=self.bg_color)
        loc_button_row2.pack(fill=tk.X, pady=5)
        
        for i, group in enumerate(location_groups):
            parent = loc_button_row1 if i < 4 else loc_button_row2
            btn = tk.Button(parent, text=group,
                           command=lambda g=group: self.select_location_group(g),
                           bg="#e8f5e9", fg="#1b5e20", font=('Arial', 9, 'bold'),
                           padx=10, pady=5, relief=tk.FLAT, cursor="hand2")
            btn.pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#c8e6c9"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#e8f5e9"))
        
        # Designation selection
        designation_frame = tk.Frame(main_frame, bg=self.bg_color)
        designation_frame.pack(fill=tk.X, pady=15)
        
        tk.Label(designation_frame, text="Job Designation *", 
                 font=('Arial', 12, 'bold'), fg="#1d2b3e", bg=self.bg_color).pack(anchor='w')
        
        self.designation_var = tk.StringVar()
        self.designation_combo = ttk.Combobox(designation_frame, textvariable=self.designation_var,
                                               values=self.designation_suggestions,
                                               font=('Arial', 11), height=20)
        self.designation_combo.pack(fill=tk.X, pady=(5, 0))
        self.designation_combo.set('Select or type a designation...')
        
        # Tree view for designations
        tree_frame = tk.Frame(main_frame, bg=self.bg_color)
        tree_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        tk.Label(tree_frame, text="📋 Available Designations by Category:", 
                 font=('Arial', 11, 'bold'), fg="#1d2b3e", bg=self.bg_color).pack(anchor='w', pady=(0, 5))
        
        tree_container = tk.Frame(tree_frame, bg=self.bg_color)
        tree_container.pack(fill=tk.BOTH, expand=True)
        
        self.tree = ttk.Treeview(tree_container, columns=("Designation",), show="tree", height=8)
        tree_scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=tree_scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        tree_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        for category, jobs in self.designation_categories.items():
            category_id = self.tree.insert("", "end", text=category, values=("",), open=True)
            for job in jobs:
                self.tree.insert(category_id, "end", text=job, values=(job,))
        
        self.tree.bind("<Double-1>", self.on_tree_select)
        
        # Location selection with tree view
        location_frame = tk.Frame(main_frame, bg=self.bg_color)
        location_frame.pack(fill=tk.X, pady=15)
        
        tk.Label(location_frame, text="Location (Optional)", 
                 font=('Arial', 12, 'bold'), fg="#1d2b3e", bg=self.bg_color).pack(anchor='w')
        
        self.location_var = tk.StringVar()
        self.location_combo = ttk.Combobox(location_frame, textvariable=self.location_var,
                                            values=self.location_suggestions,
                                            font=('Arial', 11), height=15)
        self.location_combo.pack(fill=tk.X, pady=(5, 0))
        self.location_combo.set('Select or type a location...')
        
        # Tree view for locations by region
        loc_tree_frame = tk.Frame(main_frame, bg=self.bg_color)
        loc_tree_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        tk.Label(loc_tree_frame, text="📍 Locations by Region (Double-click to select):", 
                 font=('Arial', 11, 'bold'), fg=self.group_color, bg=self.bg_color).pack(anchor='w', pady=(0, 5))
        
        loc_tree_container = tk.Frame(loc_tree_frame, bg=self.bg_color)
        loc_tree_container.pack(fill=tk.BOTH, expand=True)
        
        self.location_tree = ttk.Treeview(loc_tree_container, columns=("Location",), show="tree", height=6)
        loc_tree_scrollbar = ttk.Scrollbar(loc_tree_container, orient="vertical", command=self.location_tree.yview)
        self.location_tree.configure(yscrollcommand=loc_tree_scrollbar.set)
        
        self.location_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        loc_tree_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Add locations to tree by region
        for region, countries in self.location_groups.items():
            region_id = self.location_tree.insert("", "end", text=region, values=("",), open=True)
            for country in countries:
                self.location_tree.insert(region_id, "end", text=country, values=(country,))
        
        self.location_tree.bind("<Double-1>", self.on_location_tree_select)
        
        # Filters
        filters_frame = tk.Frame(main_frame, bg=self.bg_color)
        filters_frame.pack(fill=tk.X, pady=15)
        
        # Experience level
        tk.Label(filters_frame, text="Experience Level (Optional)", 
                 font=('Arial', 11), fg="#1d2b3e", bg=self.bg_color).pack(anchor='w')
        
        self.experience_levels = ["Any Level", "Internship", "Entry Level", 
                                   "Associate", "Mid-Senior Level", "Director", "Executive"]
        self.experience_var = tk.StringVar(value="Any Level")
        self.experience_combo = ttk.Combobox(filters_frame, textvariable=self.experience_var,
                                              values=self.experience_levels,
                                              font=('Arial', 11), state="readonly")
        self.experience_combo.pack(fill=tk.X, pady=(5, 0))
        self.experience_combo.bind('<<ComboboxSelected>>', lambda e: self.update_preview())
        
        # Job type
        job_type_frame = tk.Frame(main_frame, bg=self.bg_color)
        job_type_frame.pack(fill=tk.X, pady=15)
        
        tk.Label(job_type_frame, text="Job Type (Optional)", 
                 font=('Arial', 11), fg="#1d2b3e", bg=self.bg_color).pack(anchor='w')
        
        self.job_types = ["All Types", "Full-time", "Part-time", "Contract", 
                          "Temporary", "Internship", "Volunteer"]
        self.job_type_var = tk.StringVar(value="All Types")
        self.job_type_combo = ttk.Combobox(job_type_frame, textvariable=self.job_type_var,
                                            values=self.job_types,
                                            font=('Arial', 11), state="readonly")
        self.job_type_combo.pack(fill=tk.X, pady=(5, 0))
        self.job_type_combo.bind('<<ComboboxSelected>>', lambda e: self.update_preview())
        
        # Remote
        remote_frame = tk.Frame(main_frame, bg=self.bg_color)
        remote_frame.pack(fill=tk.X, pady=15)
        
        self.remote_var = tk.BooleanVar()
        remote_check = tk.Checkbutton(remote_frame, text="Remote jobs only", 
                                       variable=self.remote_var,
                                       font=('Arial', 11), bg=self.bg_color,
                                       fg="#1d2b3e", selectcolor=self.bg_color,
                                       command=lambda: self.update_preview())
        remote_check.pack(anchor='w')
        
        # Launch button
        button_frame = tk.Frame(main_frame, bg=self.bg_color)
        button_frame.pack(fill=tk.X, pady=30)
        
        self.launch_button = tk.Button(button_frame, 
                                        text="🔍 LAUNCH SEARCH IN CHROME 🔍",
                                        command=self.search_linkedin,
                                        bg=self.red_color, fg="white",
                                        font=('Arial', 18, 'bold'),
                                        padx=30, pady=20, relief=tk.RAISED,
                                        cursor="hand2", activebackground=self.red_hover,
                                        activeforeground="white", borderwidth=3)
        self.launch_button.pack(fill=tk.X, ipady=10)
        
        self.launch_button.bind("<Enter>", lambda e: self.launch_button.config(bg=self.red_hover, relief=tk.SUNKEN))
        self.launch_button.bind("<Leave>", lambda e: self.launch_button.config(bg=self.red_color, relief=tk.RAISED))
        
        # Test button
        test_frame = tk.Frame(main_frame, bg=self.bg_color)
        test_frame.pack(fill=tk.X, pady=10)
        
        self.test_button = tk.Button(test_frame, text="🔧 Test Chrome Connection",
                                      command=self.test_chrome, bg="#e4e6eb", fg="#1d2b3e",
                                      font=('Arial', 10), padx=15, pady=8,
                                      relief=tk.FLAT, cursor="hand2")
        self.test_button.pack()
        
        # Status and preview
        self.status_label = tk.Label(main_frame, text="", font=('Arial', 11, 'bold'), 
                                      fg="#5e6f8d", bg=self.bg_color)
        self.status_label.pack(pady=15)
        
        self.preview_label = tk.Label(main_frame, text="", font=('Arial', 9), 
                                       fg="#0a66c2", bg=self.bg_color, wraplength=740)
        self.preview_label.pack(pady=10)
        
        # Notes
        note_frame = tk.Frame(main_frame, bg="#eef3fc", highlightbackground="#cce0f5", 
                              highlightthickness=1, padx=20, pady=15)
        note_frame.pack(fill=tk.X, pady=(10, 0))
        
        tk.Label(note_frame, text="ℹ️ Important Information", 
                 font=('Arial', 11, 'bold'), bg="#eef3fc", fg="#0a66c2").pack(anchor='w')
        tk.Label(note_frame, 
                 text="✓ Using Google Chrome browser (optimized for Windows 11)\n"
                       "✓ Make sure you're already logged into LinkedIn in Chrome\n"
                       "✓ Click region buttons to select location groups\n"
                       "✓ Double-click any designation or location to select it\n"
                       "✓ Use category buttons for quick designation selection\n"
                       "✓ The big red button will launch your job search instantly",
                 font=('Arial', 9), bg="#eef3fc", fg="#5e6f8d", justify=tk.LEFT).pack(anchor='w', pady=(5, 0))
    
    def select_designation_category(self, category):
        """Select a designation from category"""
        jobs = self.designation_categories[category]
        if len(jobs) == 1:
            self.designation_var.set(jobs[0])
            self.update_preview()
        else:
            self.show_selection_popup(f"Select Designation from {category}", jobs, self.designation_var)
    
    def select_location_group(self, group):
        """Select a location from region group"""
        countries = self.location_groups[group]
        if len(countries) == 1:
            self.location_var.set(countries[0])
            self.update_preview()
        else:
            self.show_selection_popup(f"Select Location from {group}", countries, self.location_var)
    
    def show_selection_popup(self, title, items, target_var):
        """Show a popup for selection"""
        popup = tk.Toplevel(self.root)
        popup.title(title)
        popup.geometry("500x400")
        popup.configure(bg=self.bg_color)
        
        tk.Label(popup, text=title, 
                font=('Arial', 11, 'bold'), bg=self.bg_color, pady=10).pack()
        
        # Add search functionality
        search_frame = tk.Frame(popup, bg=self.bg_color)
        search_frame.pack(fill=tk.X, padx=20, pady=5)
        
        tk.Label(search_frame, text="Search:", bg=self.bg_color).pack(side=tk.LEFT, padx=5)
        search_entry = tk.Entry(search_frame, font=('Arial', 10))
        search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        
        listbox_frame = tk.Frame(popup, bg=self.bg_color)
        listbox_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        scrollbar = ttk.Scrollbar(listbox_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        listbox = tk.Listbox(listbox_frame, font=('Arial', 10), height=12, 
                            yscrollcommand=scrollbar.set)
        listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=listbox.yview)
        
        # Populate listbox
        for item in items:
            listbox.insert(tk.END, item)
        
        def filter_list():
            search_term = search_entry.get().lower()
            listbox.delete(0, tk.END)
            filtered = [item for item in items if search_term in item.lower()]
            for item in filtered:
                listbox.insert(tk.END, item)
        
        search_entry.bind('<KeyRelease>', lambda e: filter_list())
        
        def on_select():
            selection = listbox.curselection()
            if selection:
                target_var.set(listbox.get(selection[0]))
                self.update_preview()
                popup.destroy()
        
        def on_double_click(event):
            selection = listbox.curselection()
            if selection:
                target_var.set(listbox.get(selection[0]))
                self.update_preview()
                popup.destroy()
        
        listbox.bind("<Double-1>", on_double_click)
        
        button_frame = tk.Frame(popup, bg=self.bg_color)
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="Select", command=on_select,
                 bg=self.primary_color, fg="white", font=('Arial', 10),
                 padx=20, pady=5).pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="Cancel", command=popup.destroy,
                 bg="#e4e6eb", fg="#1d2b3e", font=('Arial', 10),
                 padx=20, pady=5).pack(side=tk.LEFT, padx=5)
        
        popup.update_idletasks()
        x = (popup.winfo_screenwidth() // 2) - (popup.winfo_width() // 2)
        y = (popup.winfo_screenheight() // 2) - (popup.winfo_height() // 2)
        popup.geometry(f'+{x}+{y}')
    
    def on_tree_select(self, event):
        """Handle tree selection for designations"""
        selection = self.tree.selection()
        if selection:
            item = self.tree.item(selection[0])
            value = item['text']
            if value in self.designation_suggestions:
                self.designation_var.set(value)
                self.update_preview()
                self.status_label.config(text=f"✓ Selected: {value}", fg="green")
                self.root.after(2000, lambda: self.status_label.config(text=""))
    
    def on_location_tree_select(self, event):
        """Handle tree selection for locations"""
        selection = self.location_tree.selection()
        if selection:
            item = self.location_tree.item(selection[0])
            value = item['text']
            if value in self.location_suggestions:
                self.location_var.set(value)
                self.update_preview()
                self.status_label.config(text=f"📍 Selected location: {value}", fg="green")
                self.root.after(2000, lambda: self.status_label.config(text=""))
    
    def find_chrome_path(self):
        """Find Chrome executable"""
        for path in self.chrome_paths:
            if os.path.exists(path):
                return path
        return None
    
    def check_chrome_availability(self):
        """Check Chrome availability"""
        chrome_path = self.find_chrome_path()
        if chrome_path:
            self.status_label.config(text="✓ Google Chrome found! Ready to search.", fg="green")
            self.root.after(3000, lambda: self.status_label.config(text=""))
        else:
            self.status_label.config(text="⚠️ Google Chrome not found. Please check installation.", fg="orange")
    
    def test_chrome(self):
        """Test Chrome connection"""
        chrome_path = self.find_chrome_path()
        if not chrome_path:
            messagebox.showerror("Chrome Not Found", "Google Chrome not found!")
            return
        try:
            subprocess.Popen([chrome_path, "https://www.linkedin.com"])
            self.status_label.config(text="✓ Chrome opened successfully!", fg="green")
            self.root.after(3000, lambda: self.status_label.config(text=""))
        except Exception as e:
            messagebox.showerror("Chrome Error", f"Failed to open Chrome: {str(e)}")
    
    def setup_autocomplete(self):
        """Setup autocomplete"""
        def on_designation_type(event):
            typed = self.designation_var.get().lower()
            if typed == '' or typed == 'select or type a designation...':
                self.designation_combo['values'] = self.designation_suggestions
            else:
                filtered = [item for item in self.designation_suggestions 
                           if typed in item.lower()]
                self.designation_combo['values'] = filtered
            self.update_preview()
        
        def on_location_type(event):
            typed = self.location_var.get().lower()
            if typed == '' or typed == 'select or type a location...':
                self.location_combo['values'] = self.location_suggestions
            else:
                filtered = [item for item in self.location_suggestions 
                           if typed in item.lower()]
                self.location_combo['values'] = filtered
            self.update_preview()
        
        self.designation_combo.bind('<KeyRelease>', on_designation_type)
        self.location_combo.bind('<KeyRelease>', on_location_type)
    
    def update_preview(self):
        """Update URL preview"""
        designation = self.designation_var.get().strip()
        if not designation or designation == 'Select or type a designation...':
            self.preview_label.config(text="")
            return
        
        location = self.location_var.get().strip()
        if location == 'Select or type a location...':
            location = ""
        
        params = {'keywords': designation}
        if location:
            params['location'] = location
        
        experience = self.experience_var.get()
        if experience != "Any Level":
            exp_map = {"Internship": "1", "Entry Level": "2", "Associate": "3",
                      "Mid-Senior Level": "4", "Director": "5", "Executive": "6"}
            if experience in exp_map:
                params['f_E'] = exp_map[experience]
        
        job_type = self.job_type_var.get()
        if job_type != "All Types":
            job_type_map = {"Full-time": "F", "Part-time": "P", "Contract": "C",
                           "Temporary": "T", "Internship": "I", "Volunteer": "V"}
            if job_type in job_type_map:
                params['f_JT'] = job_type_map[job_type]
        
        if self.remote_var.get():
            params['f_WT'] = "2"
        
        query_string = urllib.parse.urlencode(params)
        preview_url = f"https://www.linkedin.com/jobs/search/?{query_string}"
        display_url = preview_url if len(preview_url) <= 80 else preview_url[:77] + "..."
        self.preview_label.config(text=f"📋 Preview URL: {display_url}", fg="#0a66c2")
    
    def search_linkedin(self):
        """Search LinkedIn"""
        designation = self.designation_var.get().strip()
        if not designation or designation == 'Select or type a designation...':
            messagebox.showwarning("Input Error", "Please enter or select a job designation")
            return
        
        chrome_path = self.find_chrome_path()
        if not chrome_path:
            messagebox.showerror("Chrome Not Found", "Google Chrome not found!")
            self.copy_url_to_clipboard(designation)
            return
        
        params = {'keywords': designation, 'origin': 'JOB_SEARCH_PAGE_JOB_FILTER'}
        
        location = self.location_var.get().strip()
        if location and location != "Select or type a location...":
            params['location'] = location
        
        experience = self.experience_var.get()
        if experience != "Any Level":
            exp_map = {"Internship": "1", "Entry Level": "2", "Associate": "3",
                      "Mid-Senior Level": "4", "Director": "5", "Executive": "6"}
            if experience in exp_map:
                params['f_E'] = exp_map[experience]
        
        job_type = self.job_type_var.get()
        if job_type != "All Types":
            job_type_map = {"Full-time": "F", "Part-time": "P", "Contract": "C",
                           "Temporary": "T", "Internship": "I", "Volunteer": "V"}
            if job_type in job_type_map:
                params['f_JT'] = job_type_map[job_type]
        
        if self.remote_var.get():
            params['f_WT'] = "2"
        
        query_string = urllib.parse.urlencode(params)
        search_url = f"https://www.linkedin.com/jobs/search/?{query_string}"
        
        try:
            subprocess.Popen([chrome_path, search_url])
            original_bg = self.launch_button.cget('bg')
            self.launch_button.config(bg="#8B0000")
            self.root.after(200, lambda: self.launch_button.config(bg=original_bg))
            
            self.status_label.config(text=f"✅ Opened in Chrome: '{designation}'", fg="green")
            self.root.after(4000, lambda: self.status_label.config(text=""))
            self.root.clipboard_clear()
            self.root.clipboard_append(search_url)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Chrome: {str(e)}")
            self.copy_url_to_clipboard(designation)
    
    def copy_url_to_clipboard(self, designation):
        """Copy URL to clipboard"""
        params = {'keywords': designation}
        location = self.location_var.get().strip()
        if location and location != 'Select or type a location...':
            params['location'] = location
        query_string = urllib.parse.urlencode(params)
        search_url = f"https://www.linkedin.com/jobs/search/?{query_string}"
        self.root.clipboard_clear()
        self.root.clipboard_append(search_url)
        self.status_label.config(text="📋 URL copied to clipboard", fg="orange")

def main():
    root = tk.Tk()
    app = LinkedInJobSearch(root)
    root.update_idletasks()
    width, height = 800, 900
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    root.mainloop()

if __name__ == "__main__":
    main()