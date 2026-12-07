import flet as ft
import json, datetime, random

MAX_FREE_CHATS = 10

def load_state():
    try:
        with open("dyto_state.json") as f:
            return json.load(f)
    except:
        return {"pro": False, "chats_today": 0, "date": str(datetime.date.today()), "name": "", "email": "", "phone": "", "level": "", "goal": "", "rides": [], "history": [], "pending_code": "", "pending_email": "", "pending_phone": "", "pinned": [], "language": "English", "text_size": "Medium", "theme": "Dark", "memory_on": True, "notifications_on": True, "new_chat_startup": False, "new_chat_in": "Chat", "work_mode": False, "library_gb": 0}

def save_state(s):
    try:
        with open("dyto_state.json", "w") as f:
            json.dump(s, f)
    except:
        pass

def get_initials(name):
    if not name:
        return "DM"
    parts = name.strip().split()
    if len(parts) >= 2:
        return (parts[0][0] + parts[1][0]).upper()
    return name[:2].upper()

state = load_state()
if state.get("date") != str(datetime.date.today()):
    state["date"] = str(datetime.date.today())
    state["chats_today"] = 0
    save_state(state)

def route_intent(msg):
    m = msg.lower()
    words = ["bike", "bicycle", "cycling", "cycle", "ride", "cadence", "gear", "chain", "tire", "tyre", "brake", "pedal", "race", "training", "watt", "climb", "saddle", "helmet", "flat"]
    for w in words:
        if w in m:
            return "cycling"
    return "general"

def general_assistant(msg, state):
    m = msg.lower()
    name = state.get("name") or "friend"
    if "who created" in m or "who made" in m or "who built" in m or "creator" in m:
        return "I was created by Denis Muimi, the founder of Dyto AI and Dyt0 Atelier Group."
    if "who is denis" in m or "denis muimi" in m:
        return "Denis Muimi is the founder of Dyto AI and Dyt0 Atelier Group. A cyclist from Kenya, building Dyto AI - a General AI + Cycling Expert made in Kenya for Kenyans."
    if "atelier" in m or "dyto atelier" in m:
        return "Dyt0 Atelier Group is the company behind Dyto AI. Made in Kenya. It builds Dyto AI - your General AI for Business, School, Cycling, Farming, Health and Life. FREE + PRO coming soon!"
    if "dyto" in m and ("what" in m or "about" in m):
        return "Dyto AI is a General AI + Cycling Expert from Dyt0 Atelier Group, made in Kenya. Ask anything: business, school, farming, health, cycling. FREE 10 chats/day, PRO 200 KES/month."
    if "hello" in m or "hi" in m or "good morning" in m or "good afternoon" in m or "hey" in m:
        return "Hello " + name + "! How can I help you today? Ask me anything - cycling or general questions."
    if "business" in m:
        return "Business idea for you, " + name + ": Start small! Bike wash + service, accessories, or coaching beginners. Post on WhatsApp. Go PRO for a full plan!"
    if "kenya" in m:
        return "Kenya is a country in East Africa, known for its wildlife, beautiful landscapes, and warm people! And home to Dyto AI!"
    if "your name" in m or "what are you" in m:
        return "I am Dyto AI! Your friendly assistant and cycling expert from Dyt0 Atelier Group. Ask me anything!"
    if "thank" in m:
        return "You are welcome! Happy to help."
    if "how are you" in m:
        return "I am doing great, thanks for asking! How can I help you today?"
    return "Great question, " + name + "! I can help with cycling, business, school, farming. Try training plan or business idea!"

def cycling_specialist(msg, state):
    m = msg.lower()
    level = state.get("level") or "beginner"
    goal = state.get("goal") or "get fitter"
    if "training" in m or "plan" in m:
        return "Your " + level + " Plan (Goal: " + goal + "): Mon - Easy 45 min, Wed - Intervals 5x2 min, Sat - Long 90 min. Drink every 20 mins. Go PRO for 4-week plan!"
    if "tire" in m or "tyre" in m or "pressure" in m:
        return "Tire pressure: Road 80-100 PSI, Hybrid 50-70, MTB 25-35. Check before every ride."
    if "flat" in m:
        return "Flat fix: Remove wheel, check tire for thorn, replace tube, pump. Carry spare tube + pump!"
    if "chain" in m or "maintenance" in m:
        return "Weekly: Clean chain, lube, check brakes, check pressure."
    return "Cycling Specialist: Level - " + level + ", Goal - " + goal + ". Tip: Cadence 80-90, drink every 20 min."

def main(page: ft.Page):
    page.title = "Dyto AI"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.scroll = ft.ScrollMode.AUTO
    chat = ft.ListView(expand=True, spacing=8, auto_scroll=True, height=380)
    inp = ft.TextField(hint_text="Ask Dyto AI anything...", expand=True, border_radius=20)
    search_in = ft.TextField(hint_text="Search chats...", width=300, visible=False, border_radius=12)
    if state["pro"]:
        status = ft.Text("PRO - Unlimited", size=12, color=ft.Colors.AMBER_300)
    else:
        status = ft.Text("FREE - " + str(MAX_FREE_CHATS - state["chats_today"]) + " chats left", size=12, color=ft.Colors.GREY_400)
    def bubble_user(t):
        return ft.Container(content=ft.Text(t, color=ft.Colors.WHITE), bgcolor="#2A2A2A", padding=12, border_radius=14)
    def bubble_ai(t):
        return ft.Container(content=ft.Text(t, color=ft.Colors.WHITE), bgcolor="#1B2A2A", padding=12, border_radius=14)
    def add_user(t):
        chat.controls.append(ft.Row([bubble_user(t)], alignment=ft.MainAxisAlignment.END))
    def add_ai(t):
        chat.controls.append(bubble_ai(t))
    add_ai("Welcome to Dyto AI! I am your General AI + Cycling Expert from Dyt0 Atelier Group. What do you want to do today?")
    email_in = ft.TextField(hint_text="Email", width=300)
    phone_in = ft.TextField(hint_text="Phone e.g. 0726041412", width=300)
    name_in = ft.TextField(hint_text="Your name", value=state.get("name", ""), width=300)
    level_in = ft.TextField(hint_text="Level", value=state.get("level", ""), width=300)
    goal_in = ft.TextField(hint_text="Goal", value=state.get("goal", ""), width=300)
    code_in = ft.TextField(hint_text="Enter 6-digit code", width=300)
    code_input = ft.TextField(hint_text="Enter PRO code", width=300)
    sub_panel = ft.Column(visible=False, controls=[
        ft.Text("Dyto AI PRO", weight="bold", size=16),
        ft.Text("FREE - 0 KES - 10 chats/day"),
        ft.Text("PRO - 200 KES / month - Unlimited - Personal plans - Ride Logger - Race prep"),
        ft.Text("Pay: Send 200 KES to M-Pesa 0726041412, then enter code:"),
        code_input,
        ft.Button("Unlock PRO"),
    ])
    # --- SCROLL LOCK LOGIC ---
    def lock_chat():
        # Menu open: hide chat, stop its scrolling, only menu scrolls
        main_area.visible = False
        signup_panel.visible = False
        sub_panel.visible = False
        page.scroll = None
        chat.visible = False
    def unlock_chat():
        # Menu closed: show chat again, chat scrolls
        sidebar.visible = False
        profile_panel.visible = False
        main_area.visible = True
        chat.visible = True
        page.scroll = ft.ScrollMode.AUTO
    def close_all(e=None):
        unlock_chat()
        page.update()
    def make_code():
        c = str(random.randint(100000, 999999))
        state["pending_code"] = c
        save_state(state)
        return c
    def send_email_code(e):
        if "@" not in email_in.value or "." not in email_in.value:
            add_ai("Please enter a valid email first")
            page.update()
            return
        code = make_code()
        state["pending_email"] = email_in.value.strip()
        save_state(state)
        code_box.visible = True
        add_ai("Code sent to " + email_in.value.strip() + " Demo code: " + code)
        page.update()
    def send_phone_code(e):
        ph = phone_in.value.strip().replace(" ", "").replace("+254", "0")
        if len(ph) < 10:
            add_ai("Please enter a valid number like 0726041412")
            page.update()
            return
        code = make_code()
        state["pending_phone"] = ph
        save_state(state)
        code_box.visible = True
        wa_num = "254" + ph[1:] if ph.startswith("0") else ph
        try:
            page.launch_url("https://wa.me/" + wa_num + "?text=Your%20Dyto%20AI%20code%20is%20" + code)
        except:
            pass
        add_ai("Code sent to WhatsApp " + ph + " Code: " + code)
        page.update()
    def verify_code(e):
        if code_in.value.strip() == state.get("pending_code", "") and state.get("pending_code", "") != "":
            state["email"] = state.get("pending_email") or email_in.value.strip()
            state["phone"] = state.get("pending_phone") or phone_in.value.strip()
            state["name"] = name_in.value.strip() or state.get("name", "")
            state["level"] = level_in.value.strip()
            state["goal"] = goal_in.value.strip()
            state["pending_code"] = ""
            save_state(state)
            signup_panel.visible = False
            code_box.visible = False
            close_all()
            profile_letter.value = get_initials(state["name"])
            add_ai("Verified! Welcome " + state["name"] + "!")
            page.update()
        else:
            add_ai("Wrong code. Try again.")
            page.update()
    def google_signup(e):
        try:
            page.launch_url("https://accounts.google.com/AccountChooser")
        except:
            pass
        add_ai("Google opened - pick your account, then come back and type that email + name, then tap I Picked My Google Account.")
        google_done.visible = True
        page.update()
    def google_done_tap(e):
        if "@" not in email_in.value:
            add_ai("Type the Google email you picked first")
            page.update()
            return
        state["email"] = email_in.value.strip()
        state["name"] = name_in.value.strip() or "Google User"
        save_state(state)
        signup_panel.visible = False
        code_box.visible = False
        close_all()
        profile_letter.value = get_initials(state["name"])
        add_ai("Signed in with Google as " + state["name"] + "!")
        page.update()
    google_done = ft.Button("I Picked My Google Account", on_click=google_done_tap, visible=False)
    code_box = ft.Column(visible=False, controls=[ft.Text("Enter code", weight="bold"), code_in, ft.Button("Verify", on_click=verify_code)])
    signup_panel = ft.Column(visible=False, controls=[
        ft.Text("Create Account", weight="bold", size=18),
        ft.Button("Sign Up with Google", on_click=google_signup), google_done,
        ft.Text("Email"), email_in, ft.Button("Send Code to Email", on_click=send_email_code),
        ft.Text("Phone - WhatsApp"), phone_in, ft.Button("Send Code to WhatsApp", on_click=send_phone_code),
        name_in, level_in, goal_in, code_box,
    ])
    def toggle_sub(e):
        unlock_chat()
        sub_panel.visible = True
        main_area.visible = True
        page.update()
    def unlock(e):
        if code_input.value.strip() == "DYTO-PRO-2026":
            state["pro"] = True
            save_state(state)
            status.value = "PRO - Unlimited"
            sub_panel.visible = False
            add_ai("Welcome to PRO! Unlimited unlocked!")
        else:
            code_input.error_text = "Incorrect code"
        page.update()
    sub_panel.controls[5].on_click = unlock
    def setting_row(icon, label, value="", on_click=None, is_toggle=False, toggle_val=False, toggle_fn=None, danger=False):
        left = ft.Row([ft.Container(content=ft.Text(icon, size=16), width=36, height=36, bgcolor="#2A2A2A", border_radius=10, alignment=ft.alignment.center), ft.Text(label, size=15, color=ft.Colors.RED_300 if danger else ft.Colors.WHITE)], expand=True)
        if is_toggle:
            right = ft.Switch(value=toggle_val, on_change=toggle_fn)
        else:
            right = ft.Row([ft.Text(value, size=13, color=ft.Colors.GREY_400) if value else ft.Text(""), ft.Text(">", size=16, color=ft.Colors.GREY_400)])
        return ft.Container(content=ft.Row([left, right]), padding=12, bgcolor="#1A1A1A", border_radius=12, on_click=on_click)
    def tool_voice(e):
        close_all()
        add_ai("Voice - coming in V2.7! For now use your keyboard mic.")
        page.update()
    def tool_language(e):
        state["language"] = "Swahili" if state.get("language") == "English" else "English"
        save_state(state)
        close_all()
        add_ai("Language set to " + state["language"] + ". Karibu! / Welcome!")
        refresh_profile()
        page.update()
    def tool_text_theme(e):
        state["text_size"] = "Large" if state.get("text_size") == "Medium" else "Medium"
        save_state(state)
        close_all()
        add_ai("Text Size set to " + state["text_size"])
        refresh_profile()
        page.update()
    def toggle_memory(e):
        state["memory_on"] = e.control.value
        save_state(state)
        if state["memory_on"]:
            add_ai("Memory On - I will remember your chats.")
        else:
            add_ai("Memory Off - I will not remember your chats.")
        page.update()
    def tool_notifications(e):
        state["notifications_on"] = not state.get("notifications_on", True)
        save_state(state)
        close_all()
        if state["notifications_on"]:
            add_ai("Notifications On.")
        else:
            add_ai("Notifications Off.")
        refresh_profile()
        page.update()
    def tool_new_topic(e):
        close_all()
        chat.controls.clear()
        add_ai("New Topic started! What do you want to talk about?")
        page.update()
    def tool_search_history(e):
        close_all()
        search_in.visible = True
        add_ai("Type in Search box above to search your chats.")
        page.update()
    def toggle_startup(e):
        state["new_chat_startup"] = e.control.value
        save_state(state)
        page.update()
    def tool_new_chat_in(e):
        state["new_chat_in"] = "Library" if state.get("new_chat_in") == "Chat" else "Chat"
        save_state(state)
        close_all()
        add_ai("Start New Chat in: " + state["new_chat_in"])
        refresh_profile()
        page.update()
    def tool_work_mode(e):
        state["work_mode"] = not state.get("work_mode", False)
        save_state(state)
        close_all()
        if state["work_mode"]:
            add_ai("Work Mode On - Focused answers for business + work.")
        else:
            add_ai("Work Mode Off.")
        refresh_profile()
        page.update()
    def tool_library_storage(e):
        close_all()
        add_ai("Library storage: " + str(state.get("library_gb", 0)) + " GB / 10 GB.")
        page.update()
    def tool_privacy(e):
        close_all()
        add_ai("Privacy - Your chats stay on your phone. We never sell your data. Dyto AI by Dyt0 Atelier Group.")
        page.update()
    def tool_help(e):
        close_all()
        add_ai("Help - Ask: Who is Denis Muimi? What is Dyt0 Atelier Group? Training plan, Business idea.")
        page.update()
    def tool_about(e):
        close_all()
        add_ai("About Dyto AI - Version 2.6.1. General AI + Cycling Expert. From Dyt0 Atelier Group, Made in Kenya. Creator: Denis Muimi.")
        page.update()
    def tool_discord(e):
        close_all()
        add_ai("Join Us - Follow Dyt0 Atelier Group on WhatsApp / Instagram for launch updates.")
        page.update()
    def tool_switch_account(e):
        close_all()
        signup_panel.visible = True
        add_ai("Switch Accounts - Sign in with another Email / Phone / Google below.")
        page.update()
    def tool_logout(e):
        state["name"] = ""
        state["email"] = ""
        state["phone"] = ""
        state["history"] = []
        state["pinned"] = []
        save_state(state)
        close_all()
        chat.controls.clear()
        profile_letter.value = "DM"
        add_ai("Logged out. Tap Profile to sign in again.")
        page.update()
    def refresh_profile():
        profile_rows.controls.clear()
        profile_rows.controls.extend([
            ft.Container(content=ft.Column([ft.Text("Profile", size=48), ft.Text(state.get("name") or "dyke dee", size=20, weight="bold"), ft.Text("@" + (state.get("phone") or "613335810"), size=13, color=ft.Colors.GREY_400), ft.Button("Dyto Account", on_click=tool_about)], horizontal_alignment=ft.CrossAxisAlignment.CENTER), padding=16, alignment=ft.alignment.center),
            ft.Text("Settings", weight="bold"),
            setting_row("Voice", "Voice", "", tool_voice),
            setting_row("Lang", "Language", state.get("language", "English"), tool_language),
            setting_row("Text", "Text Size and Theme", state.get("text_size", "Medium"), tool_text_theme),
            setting_row("Brain", "Memory", "On" if state.get("memory_on") else "Off", None, True, state.get("memory_on", True), toggle_memory),
            setting_row("Bell", "Notifications", "", tool_notifications),
            ft.Text("Chats", weight="bold"),
            setting_row("New", "Start New Topic", "", tool_new_topic),
            setting_row("Search", "Search Chat History", "", tool_search_history),
            setting_row("Chat", "Start New Chat on Startup", "", None, True, state.get("new_chat_startup", False), toggle_startup),
            setting_row("Zap", "Start New Chat in", state.get("new_chat_in", "Chat"), tool_new_chat_in),
            setting_row("Work", "Work Mode", "On" if state.get("work_mode") else "Off", tool_work_mode),
            setting_row("Lib", "Library storage", str(state.get("library_gb", 0)) + " GB / 10 GB", tool_library_storage),
            ft.Text("Support", weight="bold"),
            setting_row("Lock", "Privacy and Permissions", "", tool_privacy),
            setting_row("Help", "Help and Feedback", "", tool_help),
            setting_row("Info", "About Dyto", "", tool_about),
            setting_row("Chat", "Join Us on Discord", "", tool_discord),
            ft.Text("Account", weight="bold"),
            setting_row("Switch", "Switch Accounts", "2", tool_switch_account),
            setting_row("Out", "Log Out", "", tool_logout, danger=True),
            ft.Text("Version: 2.6.1", size=11, color=ft.Colors.GREY_400),
        ])
        page.update()
    profile_rows = ft.Column(controls=[])
    profile_panel = ft.ListView(visible=False, expand=True, spacing=8, height=600, controls=[profile_rows])
    refresh_profile()
    def tool_training(e):
        close_all()
        add_user("Training Plan")
        add_ai(cycling_specialist("training plan", state))
        page.update()
    def tool_tire(e):
        close_all()
        add_user("Tire Pressure")
        add_ai(cycling_specialist("tire pressure", state))
        page.update()
    def tool_ride(e):
        close_all()
        state["rides"].append(str(datetime.date.today()))
        save_state(state)
        add_ai("Ride logged! Total: " + str(len(state["rides"])) + " rides")
        page.update()
    def show_history(e):
        close_all()
        hist = state.get("history", [])
        if not hist:
            add_ai("No history yet. Start chatting!")
        else:
            add_ai("Recent Conversations:")
            for h in hist[-5:]:
                add_ai("You: " + h["q"] + " | Dyto AI: " + h["a"][:100] + "...")
        page.update()
    def pin_chat(q, a):
        def _tap(e):
            pinned = state.get("pinned", [])
            item = {"q": q, "a": a}
            if item in pinned:
                pinned.remove(item)
                add_ai("Unpinned: " + q[:30])
            else:
                pinned.insert(0, item)
                add_ai("Pinned: " + q[:30])
            state["pinned"] = pinned[:10]
            save_state(state)
            refresh_sidebar()
            page.update()
        return _tap
    def open_chat(q, a):
        def _tap(e):
            close_all()
            add_user(q)
            add_ai(a)
            page.update()
        return _tap
        def refresh_sidebar():
        chats_col.controls.clear()
        chats_col.controls.append(ft.Text("Pinned", weight="bold", size=13))
        pinned = state.get("pinned", [])
        if not pinned:
            chats_col.controls.append(ft.Text("No pinned chats yet. Tap pin on any chat to pin it.", size=12, color=ft.Colors.GREY_400))
        else:
            for p in pinned:
                chats_col.controls.append(ft.Row([ft.Button(p["q"][:28], on_click=open_chat(p["q"], p["a"]), expand=True), ft.Button("Pin", on_click=pin_chat(p["q"], p["a"]))]))
        chats_col.controls.append(ft.Text("Chats", weight="bold", size=13))
        hist = state.get("history", [])
        if not hist:
            chats_col.controls.append(ft.Text("No chats yet - start a new chat.", size=12, color=ft.Colors.GREY_400))
        else:
            for h in hist[-7:][::-1]:
                chats_col.controls.append(ft.Row([ft.Button(h["q"][:28], on_click=open_chat(h["q"], h["a"]), expand=True), ft.Button("Pin", on_click=pin_chat(h["q"], h["a"]))]))
    def do_search(e):
        q = search_in.value.lower().strip()
        if not q:
            return
        close_all()
        found = [h for h in state.get("history", []) if q in h["q"].lower() or q in h["a"].lower()]
        if not found:
            add_ai("No chats found for " + q)
        else:
            add_ai("Found " + str(len(found)) + " chat(s) for " + q)
            for h in found[-3:]:
                add_ai("You: " + h["q"] + " | Dyto AI: " + h["a"][:100] + "...")
        page.update()
    search_in.on_submit = do_search
    def show_profile(e):
        sidebar.visible = False
        main_area.visible = False
        profile_panel.visible = True
        signup_panel.visible = False
        sub_panel.visible = False
        page.scroll = None
        chat.visible = False
        refresh_profile()
        page.update()
    def toggle_menu(e):
        if sidebar.visible:
            close_all()
        else:
            lock_chat()
            sidebar.visible = True
            profile_panel.visible = False
            refresh_sidebar()
        page.update()
    def new_chat(e):
        close_all()
        chat.controls.clear()
        add_ai("New chat started! What can I help you with?")
        page.update()
    def voice_tap(e):
        close_all()
        add_ai("Voice coming in V2.7. For now use keyboard mic.")
        page.update()
    def send(e):
        if sidebar.visible or profile_panel.visible:
            return
        msg = inp.value.strip()
        if not msg:
            return
        if not state["pro"] and state["chats_today"] >= MAX_FREE_CHATS:
            add_ai("You have used all 10 free chats for today! Come back tomorrow or go PRO.")
            sub_panel.visible = True
            page.update()
            return
        intent = route_intent(msg)
        add_user(msg)
        inp.value = ""
        page.update()
        if intent == "cycling":
            reply = cycling_specialist(msg, state)
        else:
            reply = general_assistant(msg, state)
        add_ai(reply)
        state["chats_today"] += 1
        state["history"].append({"q": msg, "a": reply})
        save_state(state)
        if not state["pro"]:
            status.value = "FREE - " + str(MAX_FREE_CHATS - state["chats_today"]) + " chats left"
        page.update()
    def quick_ask(text):
        def _tap(e):
            if sidebar.visible or profile_panel.visible:
                return
            inp.value = text
            send(None)
        return _tap
    inp.on_submit = send
    chats_col = ft.Column(controls=[])
    def menu_btn(text, fn):
        return ft.Button(text, on_click=fn, width=320)
    sidebar = ft.ListView(visible=False, expand=True, spacing=8, height=600, controls=[
        ft.Row([ft.Text("Dyto AI", size=22, weight="bold"), ft.Button("Search", on_click=lambda e: setattr(search_in, "visible", True) or page.update())]),
        search_in,
        menu_btn("Images", lambda e: (close_all(), add_ai("Images - Describe an image and I will help you plan it."), page.update())),
        menu_btn("Library", lambda e: (close_all(), add_ai("Library - Your saved guides live here."), page.update())),
        menu_btn("Customize", lambda e: (close_all(), add_ai("Customize - Tell me your level + goal in Profile."), page.update())),
        menu_btn("Projects", lambda e: (close_all(), add_ai("Projects - Your training plans organized."), page.update())),
        menu_btn("Remote", lambda e: (close_all(), add_ai("Remote - Sync across devices coming soon."), page.update())),
        menu_btn("Explore", lambda e: (close_all(), add_ai("Explore - Routes, events, business ideas in Kenya."), page.update())),
        menu_btn("Training Plan", tool_training),
        menu_btn("Tire Pressure", tool_tire),
        menu_btn("Log Ride", tool_ride),
        chats_col,
        menu_btn("Subscription / PRO", toggle_sub),
        menu_btn("Profile / Settings", show_profile),
        menu_btn("Help", lambda e: (close_all(), add_ai("Help - Ask anything!"), page.update())),
        menu_btn("Close Menu", toggle_menu),
    ])
    chips = ft.Row([ft.Button("Training Plan", on_click=quick_ask("training plan")), ft.Button("Business Idea", on_click=quick_ask("business idea")), ft.Button("About Dyt0", on_click=quick_ask("Do you know about Dyt0 Atelier Group"))])
    profile_letter = ft.Text(get_initials(state.get("name", "")), size=14, weight="bold")
    profile_btn = ft.Button(content=profile_letter, on_click=show_profile)
    top_bar = ft.Container(content=ft.Row([ft.Button("Menu", on_click=toggle_menu), ft.Text("Dyto AI", size=20, weight="bold"), ft.Text("V2.6.1", size=11), status]), padding=10, bgcolor="#111111")
    header = ft.Container(content=ft.Row([ft.Text("General AI + Cycling Expert", size=14), ft.Text("Made in Kenya", size=11)]), padding=8)
    main_area = ft.Column(controls=[header, chips, chat, ft.Row([inp, ft.Button("Send", on_click=send)])])
    bottom_bar = ft.Container(content=ft.Row([ft.Button("New Chat", on_click=new_chat), profile_btn, ft.Button("Voice", on_click=voice_tap)]), padding=8, bgcolor="#111111")
    page.add(top_bar, sidebar, profile_panel, signup_panel, sub_panel, main_area, bottom_bar)

ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")