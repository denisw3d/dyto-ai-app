import flet as ft
import json, datetime, random

MAX_FREE_CHATS = 10

def load_state():
    try:
        with open("dyto_state.json") as f:
            return json.load(f)
    except:
        return {
            "pro": False, "chats_today": 0, "date": str(datetime.date.today()),
            "name": "", "email": "", "phone": "", "level": "", "goal": "",
            "rides": [], "history": [], "pending_code": "", "pending_email": "",
            "pending_phone": "", "pinned": []
        }

def save_state(s):
    try:
        with open("dyto_state.json", "w") as f:
            json.dump(s, f)
    except:
        pass

state = load_state()
if state.get("date") != str(datetime.date.today()):
    state["date"] = str(datetime.date.today())
    state["chats_today"] = 0
    save_state(state)

def route_intent(msg):
    m = msg.lower()
    cycling_words = ["bike", "bicycle", "cycling", "cycle", "ride", "cadence", "gear", "chain", "tire", "tyre", "brake", "pedal", "race", "training", "watt", "climb", "saddle", "helmet", "flat"]
    for w in cycling_words:
        if w in m:
            return "cycling"
    return "general"

def general_assistant(msg, state):
    m = msg.lower()
    name = state.get("name") or "friend"
    # ONLY say creator when user explicitly asks - never in every reply
    if "who created" in m or "who made" in m or "who built" in m or "creator" in m or "who is your creator" in m:
        return "✨ I was created by Denis Muimi, the founder of Dyto AI. 🚲"
    if "hello" in m or "hi" in m or "good morning" in m or "good afternoon" in m or "good evening" in m or "hey" in m:
        return f"👋 Hello {name}! 😊 How can I help you today? Ask me anything — cycling 🚲 or general questions 💡"
    if "business" in m:
        return f"💡 Business idea for you, {name}: Start small! 🚀 Bike wash + service 🧽, accessories 🛒, or coaching beginners 🚲. Post on 【entity-WhatsApp¦canonical_name=WhatsApp】 📱. Go PRO ⭐ for a full plan!"
    if "kenya" in m:
        return "🇰🇪 Kenya is a country in East Africa, known for its wildlife, beautiful landscapes, and warm people! 😊"
    if "your name" in m or "what are you" in m:
        return "I'm Dyto AI! 🤖 Your friendly assistant and cycling expert. Ask me anything — I'm here to help! 😊"
    if "thank" in m:
        return "You're welcome! 😊 Happy to help. Feel free to ask anything else! 💡"
    if "how are you" in m:
        return "I'm doing great, thanks for asking! 😊 How about you? How can I help you today?"
    return f"🤔 That's a great question, {name}! ✨ I can help with cycling 🚲, business ideas 💡, and more. Try 'training plan 💪' or ask me another question!"

def cycling_specialist(msg, state):
    m = msg.lower()
    level = state.get("level") or "beginner"
    goal = state.get("goal") or "get fitter"
    if "training" in m or "plan" in m:
        return f"💪🚲 Your {level} Plan (Goal: {goal} 🎯): Mon — Easy 45 min ride, Wed — Intervals (5x2 min) 🔥, Sat — Long easy ride 90 min 🌿. Drink every 20 mins 💧. Go PRO ⭐ for a full 4-week personalized plan!"
    if "tire" in m or "tyre" in m or "pressure" in m:
        return "🛞 Recommended tire pressure: Road — 80–100 PSI, Hybrid — 50–70 PSI, Mountain Bike — 25–35 PSI ⛰️. Always check before every ride ✅."
    if "flat" in m:
        return "😖 Flat fix 🛠️: 1. Remove wheel 🔧 2. Check tire for thorns 🌵 3. Replace tube 🔄 4. Inflate 💨. Always carry a spare tube + pump! 🎒"
    if "chain" in m or "maintenance" in m:
        return "🔧 Weekly care: Clean chain 🧹, lube 💧, check brakes 🛑, check pressure 🛞. Your bike will last longer! ❤️🚲"
    return f"🚲 Cycling Specialist: Level — {level} 🎯, Goal — {goal}. 💡 Tip: Cadence 80–90 RPM 🔄, drink every 20 min 💧. Ask me 'training plan' or 'tire pressure' anytime!"

def main(page: ft.Page):
    page.title = "Dyto AI"
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = ft.ScrollMode.AUTO
    chat = ft.ListView(expand=True, spacing=10, auto_scroll=True, height=360)
    inp = ft.TextField(hint_text="Ask Dyto AI anything... 😊", expand=True)
    search_in = ft.TextField(hint_text="Search chats 🔍", width=280, visible=False)
    if state["pro"]:
        status = ft.Text("⭐ PRO — Unlimited chats", size=12)
    else:
        remaining = MAX_FREE_CHATS - state["chats_today"]
        status = ft.Text(f"FREE — {remaining} chats left today", size=12)
    # Welcome - NO creator line here anymore
    chat.controls.append(ft.Text("Dyto AI: 👋 Welcome! I'm Dyto AI — your cycling expert + general assistant. 🚲💡 How can I help you today?", color=ft.Colors.CYAN_200))
    email_in = ft.TextField(hint_text="Email 📧", width=280)
    phone_in = ft.TextField(hint_text="Phone 📱", width=280)
    name_in = ft.TextField(hint_text="Your name", value=state.get("name", ""), width=280)
    level_in = ft.TextField(hint_text="Level", value=state.get("level", ""), width=280)
    goal_in = ft.TextField(hint_text="Goal", value=state.get("goal", ""), width=280)
    code_in = ft.TextField(hint_text="Enter 6-digit code 🔑", width=280)
    code_input = ft.TextField(hint_text="Enter PRO code", width=280)
    sub_panel = ft.Column(visible=False, controls=[
        ft.Text("FREE — 0 KES 😊", weight="bold"),
        ft.Text(f"{MAX_FREE_CHATS} chats per day"),
        ft.Text("PRO — 200 KES / month ⭐", weight="bold"),
        ft.Text("Unlimited chats • Personal plans • Ride logger • Race prep 🏆"),
        ft.Text("Pay via M-Pesa: 0726041412, then enter code:"),
        code_input,
        ft.Button("Unlock PRO ⭐"),
    ])
    def close_menu(e=None):
        sidebar.visible = False
        signup_panel.visible = False
        sub_panel.visible = False
        page.update()
    def make_code():
        c = str(random.randint(100000, 999999))
        state["pending_code"] = c
        save_state(state)
        return c
    def send_email_code(e):
        if "@" not in email_in.value or "." not in email_in.value:
            chat.controls.append(ft.Text("Dyto AI: Enter a valid email first 📧"))
            page.update()
            return
        code = make_code()
        state["pending_email"] = email_in.value.strip()
        save_state(state)
        code_box.visible = True
        chat.controls.append(ft.Text(f"Dyto AI: ✅ Code sent to {email_in.value.strip()} 📧"))
        chat.controls.append(ft.Text(f"Demo code: {code} 🔑 Enter it below."))
        page.update()
    def send_phone_code(e):
        ph = phone_in.value.strip().replace(" ", "").replace("+254", "0")
        if len(ph) < 10:
            chat.controls.append(ft.Text("Dyto AI: Enter a valid number like 0726041412 📱"))
            page.update()
            return
        code = make_code()
        state["pending_phone"] = ph
        save_state(state)
        code_box.visible = True
        wa_num = "254" + ph[1:] if ph.startswith("0") else ph
        wa_text = f"Your Dyto AI code is {code}"
        try:
            page.launch_url(f"https://wa.me/{wa_num}?text={wa_text.replace(' ', '%20')}")
        except:
            pass
        chat.controls.append(ft.Text(f"Dyto AI: ✅ Code sent to 【entity-WhatsApp¦canonical_name=WhatsApp】 💬 — Code: {code}"))
        page.update()
    def verify_code(e):
        if code_in.value.strip() == state.get("pending_code", "") and state.get("pending_code", "") != "":
            state["email"] = state.get("pending_email") or email_in.value.strip()
            state["phone"] = state.get("pending_phone") or phone_in.value.strip()
            state["name"] = name_in.value.strip() or state.get("name", "")
            state["level"] = level_in.value.strip() or state.get("level", "")
            state["goal"] = goal_in.value.strip() or state.get("goal", "")
            state["pending_code"] = ""
            save_state(state)
            signup_panel.visible = False
            code_box.visible = False
            close_menu()
            chat.controls.append(ft.Text(f"Dyto AI: 🎉 Welcome {state['name']}! Signed up successfully ❤️"))
            page.update()
        else:
            chat.controls.append(ft.Text("Dyto AI: ❌ Wrong code. Try again."))
            page.update()
    def google_signup(e):
        try:
            page.launch_url("https://accounts.google.com/AccountChooser")
        except:
            pass
        chat.controls.append(ft.Text("Dyto AI: 🔍 Pick your Google account, then come back and enter your email + name."))
        google_done.visible = True
        page.update()
    def google_done_tap(e):
        if "@" not in email_in.value:
            chat.controls.append(ft.Text("Dyto AI: Enter your Google email first 📧"))
            page.update()
            return
        state["email"] = email_in.value.strip()
        state["name"] = name_in.value.strip() or "Google User"
        state["level"] = level_in.value.strip()
        state["goal"] = goal_in.value.strip()
        save_state(state)
        signup_panel.visible = False
        code_box.visible = False
        close_menu()
        chat.controls.append(ft.Text(f"Dyto AI: 🎉 Welcome {state['name']}! Signed in with Google ✅"))
        page.update()
    google_done = ft.Button("✅ I've selected my account", on_click=google_done_tap, visible=False)
    code_box = ft.Column(visible=False, controls=[
        ft.Text("Enter verification code 🔑", weight="bold"),
        code_in,
        ft.Button("Verify ✅", on_click=verify_code),
    ])
    signup_panel = ft.Column(visible=False, controls=[
        ft.Text("Create Account ✨", weight="bold", size=16),
        ft.Text("1. 🔍 Google — Fastest"),
        ft.Button("Sign up with Google", on_click=google_signup),
        google_done,
        ft.Text("2. 📧 Email verification"),
        email_in,
        ft.Button("Send Code to Email", on_click=send_email_code),
        ft.Text("3. 💬 【entity-WhatsApp¦canonical_name=WhatsApp】 verification"),
        phone_in,
        ft.Button("Send Code to 【entity-WhatsApp¦canonical_name=WhatsApp】", on_click=send_phone_code),
        ft.Text("Your details:"),
        name_in, level_in, goal_in, code_box,
    ])
    def toggle_sub(e):
        close_menu()
        sub_panel.visible = not sub_panel.visible
        page.update()
    def unlock(e):
        if code_input.value.strip() == "DYTO-PRO-2026":
            state["pro"] = True
            save_state(state)
            status.value = "⭐ PRO — Unlimited chats"
            sub_panel.visible = False
            chat.controls.append(ft.Text("🎉 Welcome to PRO! Unlimited unlocked! 🏆"))
        else:
            code_input.error_text = "Incorrect code"
        page.update()
    sub_panel.controls[6].on_click = unlock
    # --- SIDEBAR FUNCTIONS - ChatGPT format from your photo ---
    def tool_images(e):
        close_menu()
        chat.controls.append(ft.Text("🖼️ Images — Generate & view images. Coming soon! 📷 Describe an image and I'll help you plan it."))
        page.update()
    def tool_library(e):
        close_menu()
        chat.controls.append(ft.Text("📚 Library — Cycling guides, tips, and resources will live here. 😊"))
        page.update()
    def tool_customize(e):
        close_menu()
        chat.controls.append(ft.Text("⚙️ Customize — Preferences & settings. Coming soon! 🎨 Tell me your level and goal to customize."))
        page.update()
    def tool_projects(e):
        close_menu()
        chat.controls.append(ft.Text("📁 Projects — Organize your training plans and goals here. Coming in V2.4! 🚀"))
        page.update()
    def tool_remote(e):
        close_menu()
        chat.controls.append(ft.Text("🔗 Remote — Sync data across devices. Coming soon! ☁️"))
        page.update()
    def tool_explore(e):
        close_menu()
        chat.controls.append(ft.Text("🔍 Explore — Discover new routes, events, and business ideas. Coming soon! 🌍"))
        page.update()
    def tool_training(e):
        close_menu()
        chat.controls.append(ft.Text("You: 💪 Training Plan"))
        chat.controls.append(ft.Text("Dyto AI: " + cycling_specialist("training plan", state)))
        page.update()
    def tool_tire(e):
        close_menu()
        chat.controls.append(ft.Text("You: 🛞 Tire Pressure"))
        chat.controls.append(ft.Text("Dyto AI: " + cycling_specialist("tire pressure", state)))
        page.update()
    def tool_ride(e):
        close_menu()
        state["rides"].append(str(datetime.date.today()))
        save_state(state)
        chat.controls.append(ft.Text(f"Dyto AI: 🚲 Ride logged! Total: {len(state['rides'])} rides. Keep it up! 💪"))
        page.update()
    def show_history(e):
        close_menu()
        history = state.get("history", [])
        if not history:
            chat.controls.append(ft.Text("Dyto AI: No history yet. Start chatting! 😊"))
        else:
            chat.controls.append(ft.Text("--- 📜 Recent Conversations ---"))
            for h in history[-5:]:
                chat.controls.append(ft.Text(f"You: {h['q']}"))
                chat.controls.append(ft.Text(f"Dyto AI: {h['a'][:100]}..."))
        page.update()
    def open_chat_item(q, a):
        def _tap(e):
            close_menu()
            chat.controls.append(ft.Text("You: " + q, weight="bold"))
            chat.controls.append(ft.Text("Dyto AI: " + a))
            page.update()
        return _tap
    def refresh_sidebar_chats():
        # Rebuild Pinned + Chats section from history
        chats_col.controls.clear()
        chats_col.controls.append(ft.Text("Pinned", size=14))
        pinned = state.get("pinned", [])
        if not pinned:
            chats_col.controls.append(ft.Text("📌 The Immense irresistibl... (Pin a chat to see it here)", size=12))
        else:
            for p in pinned:
                chats_col.controls.append(ft.Button(p[:32], on_click=open_chat_item(p, "Pinned chat")))
        chats_col.controls.append(ft.Text("Chats", size=14))
        hist = state.get("history", [])
        if not hist:
            chats_col.controls.append(ft.Text("No chats yet — start a new chat below", size=12))
        else:
            for h in hist[-7:]:
                chats_col.controls.append(ft.Button(h["q"][:32], on_click=open_chat_item(h["q"], h["a"])))
        page.update()
    def toggle_search(e):
        search_in.visible = not search_in.visible
        page.update()
    def do_search(e):
        q = search_in.value.lower().strip()
        if not q:
            return
        close_menu()
        found = [h for h in state.get("history", []) if q in h["q"].lower() or q in h["a"].lower()]
        if not found:
            chat.controls.append(ft.Text(f"Dyto AI: No chats found for '{q}' 🔍"))
        else:
            chat.controls.append(ft.Text(f"--- 🔍 Found {len(found)} chat(s) for '{q}' ---"))
            for h in found[-3:]:
                chat.controls.append(ft.Text(f"You: {h['q']}"))
                chat.controls.append(ft.Text(f"Dyto AI: {h['a'][:100]}..."))
        page.update()
    search_in.on_submit = do_search
    def new_chat(e):
        close_menu()
        chat.controls.clear()
        chat.controls.append(ft.Text("Dyto AI: 👋 New chat started! What can I help you with? 😊"))
        page.update()
    def show_profile(e):
        close_menu()
        signup_panel.visible = True
        page.update()
    def show_help(e):
        close_menu()
        chat.controls.append(ft.Text("❓ Help — Dyto AI is your cycling + general assistant. Ask me anything! 💪🚲"))
        page.update()
    def voice_tap(e):
        close_menu()
        chat.controls.append(ft.Text("Dyto AI: Voice coming in V2.5 🎤. For now use your keyboard mic to speak-to-text."))
        page.update()
    def toggle_menu(e):
        sidebar.visible = not sidebar.visible
        signup_panel.visible = False
        sub_panel.visible = False
        if sidebar.visible:
            refresh_sidebar_chats()
        page.update()
    def send(e):
        msg = inp.value.strip()
        if not msg:
            return
        if not state["pro"] and state["chats_today"] >= MAX_FREE_CHATS:
            chat.controls.append(ft.Text("⚠️ You've used all 10 free chats for today! Come back tomorrow or go PRO ⭐."))
            sub_panel.visible = True
            page.update()
            return
        intent = route_intent(msg)
        chat.controls.append(ft.Text("You: " + msg, weight="bold"))
        inp.value = ""
        page.update()
        if intent == "cycling":
            reply = cycling_specialist(msg, state)
        else:
            reply = general_assistant(msg, state)
        chat.controls.append(ft.Text("Dyto AI: " + reply))
        state["chats_today"] += 1
        state["history"].append({"q": msg, "a": reply})
        save_state(state)
        if not state["pro"]:
            remaining = MAX_FREE_CHATS - state["chats_today"]
            status.value = f"FREE — {remaining} chats left today"
        page.update()
    inp.on_submit = send
    chats_col = ft.Column(controls=[])
    # --- SIDEBAR - EXACT FORMAT FROM YOUR PHOTO ---
    sidebar = ft.Column(visible=False, controls=[
        ft.Row([ft.Text("Dyto AI", size=22, weight="bold"), ft.Button("🔍", on_click=toggle_search)]),
        search_in,
        ft.Button("🖼️  Images", on_click=tool_images),
        ft.Button("📚  Library", on_click=tool_library),
        ft.Button("⚙️  Customize", on_click=tool_customize),
        ft.Button("📁  Projects", on_click=tool_projects),
        ft.Button("🔗  Remote", on_click=tool_remote),
        ft.Button("🔍  Explore", on_click=tool_explore),
        ft.Button("💪  Training Plan", on_click=tool_training),
        ft.Button("🛞  Tire Pressure", on_click=tool_tire),
        ft.Button("🚲  Log Ride", on_click=tool_ride),
        chats_col,
        ft.Button("⭐  Subscription / PRO", on_click=toggle_sub),
        ft.Button("👤  Sign Up / Profile", on_click=show_profile),
        ft.Button("❓  Help", on_click=show_help),
        ft.Button("❌  Close Menu", on_click=toggle_menu),
    ])
    profile_letter = (state.get("name")[:2].upper() if state.get("name") else "DE")
    top_bar = ft.Row([ft.Button("☰ Menu", on_click=toggle_menu), ft.Text("Dyto AI", size=20, weight="bold"), ft.Text("V2.4", size=12)])
    logo = ft.Image(src="dyto_logo.png", width=80, height=80)
    bottom_bar = ft.Row([ft.Button("✏️  Chat", on_click=new_chat), ft.Button(profile_letter, on_click=show_profile), ft.Button("🎤", on_click=voice_tap)])
    page.add(top_bar, logo, ft.Text("General AI + Cycling Expert 🚲", size=14), status, sidebar, signup_panel, sub_panel, chat, ft.Row([inp, ft.Button("Send ➡️", on_click=send)]), bottom_bar)

ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")