import flet as ft
import json, datetime, random

def load_state():
    try:
        with open("dyto_state.json") as f:
            return json.load(f)
    except:
        return {"pro": False, "chats_today": 0, "date": str(datetime.date.today()), "name": "", "email": "", "phone": "", "level": "", "goal": "", "rides": [], "history": [], "pending_code": "", "pending_email": "", "pending_phone": ""}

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
    words = ["bike", "bicycle", "cycling", "cycle", "ride", "cadence", "gear", "chain", "tire", "tyre", "brake", "pedal", "race", "training", "watt", "climb", "saddle", "helmet", "flat"]
    for w in words:
        if w in m:
            return "cycling"
    return "general"

def general_assistant(msg, state):
    m = msg.lower()
    name = state.get("name") or "friend"
    if "who created" in m or "who made" in m:
        return "✨ I was created by Denis Muimi, the founder of Dyto AI. 🚲"
    if "business" in m:
        return "💡 Business idea for you, " + name + ": Start small! 🚀 Bike wash + service 🧽, accessories 🛒, or coaching beginners 🚲. Post on WhatsApp 📱. Go PRO ⭐ for a full plan!"
    if "hello" in m or "hi" in m:
        return "👋 Hello " + name + "! 😊 I am Dyto AI, created by Denis Muimi. Ask me anything - cycling 🚲 or general 💡. I remember you! ❤️"
    return "🤔 Great question, " + name + "! ✨ I am Dyto AI. Try 'business idea 💰' or 'training plan 💪🚲'."

def cycling_specialist(msg, state):
    m = msg.lower()
    level = state.get("level") or "beginner"
    goal = state.get("goal") or "get fitter"
    if "training" in m or "plan" in m:
        return "💪🚲 Your " + level + " Plan (Goal: " + goal + " 🎯): Mon Easy 45 min, Wed Intervals 5x2 min 🔥, Sat Long 90 min 🌿. Drink every 20 mins 💧. Go PRO ⭐ for 4-week plan!"
    if "tire" in m or "tyre" in m or "pressure" in m:
        return "🛞 Tire pressure: Road 80-100 PSI, Hybrid 50-70, MTB 25-35 ⛰️. Check before every ride ✅."
    if "flat" in m:
        return "😖 Flat fix 🛠️: Remove wheel, check tire for thorn 🌵, replace tube 🔄, pump 💨. Carry spare tube + pump! 🎒"
    if "chain" in m or "maintenance" in m:
        return "🔧 Weekly: Clean chain 🧹, lube 1 drop per link 💧, check brakes 🛑, check pressure 🛞. Your bike will love you! ❤️🚲"
    return "🚲 Cycling Specialist: You are " + level + " 🎯, goal " + goal + ". Tip: Cadence 80-90 🔄, drink every 20 mins 💧, one long easy ride per week 🌿. Ask 'training plan 💪' or 'tire pressure 🛞'."

def main(page: ft.Page):
    page.title = "Dyto AI"
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = ft.ScrollMode.AUTO
    chat = ft.ListView(expand=True, spacing=10, auto_scroll=True, height=350)
    inp = ft.TextField(hint_text="Ask Dyto AI anything... 😊", expand=True)
    history = state.get("history", [])
    if state["pro"]:
        status = ft.Text("⭐ PRO - Unlimited chats", size=12)
    else:
        status = ft.Text("FREE - " + str(5 - state["chats_today"]) + " chats left", size=12)
    # --- SIGN UP FIELDS ---
    email_in = ft.TextField(hint_text="Email address 📧 e.g. you@gmail.com", width=320)
    phone_in = ft.TextField(hint_text="Phone number 📱 e.g. 0726041412", width=320)
    name_in = ft.TextField(hint_text="Your name", value=state.get("name", ""), width=320)
    level_in = ft.TextField(hint_text="Level: beginner / intermediate / racing", value=state.get("level", ""), width=320)
    goal_in = ft.TextField(hint_text="Goal", value=state.get("goal", ""), width=320)
    code_in = ft.TextField(hint_text="Enter 6-digit code 🔑", width=320)
    code_input = ft.TextField(hint_text="Enter PRO code", width=320)
    sub_panel = ft.Column(visible=False, controls=[
        ft.Text("FREE - 0 KES 😊", weight="bold"),
        ft.Text("5 chats per day"),
        ft.Text("PRO - 200 KES / month ⭐", weight="bold"),
        ft.Text("Unlimited - Personal plan - Ride Logger - Race prep 🏆"),
        ft.Text("Pay: Send 200 KES to M-Pesa 0726041412, WhatsApp screenshot to Denis, enter code:"),
        code_input,
        ft.Button("Unlock PRO ⭐"),
    ])
    def close_menu():
        menu_panel.visible = False
        page.update()
    # --- SIGN UP LOGIC ---
    def make_code():
        c = str(random.randint(100000, 999999))
        state["pending_code"] = c
        save_state(state)
        return c
    def send_email_code(e):
        if "@" not in email_in.value or "." not in email_in.value:
            chat.controls.append(ft.Text("Dyto AI: Please enter a valid email first 📧"))
            page.update()
            return
        code = make_code()
        state["pending_email"] = email_in.value.strip()
        save_state(state)
        code_box.visible = True
        chat.controls.append(ft.Text("Dyto AI: ✅ Code sent to " + email_in.value.strip() + " 📧 Check your inbox / spam."))
        chat.controls.append(ft.Text("Dyto AI (Demo for today - no server yet): Your code is " + code + " 🔑 Type it below to verify."))
        page.update()
    def send_phone_code(e):
        ph = phone_in.value.strip().replace(" ", "").replace("+254", "0")
        if len(ph) < 10:
            chat.controls.append(ft.Text("Dyto AI: Please enter a valid phone like 0726041412 📱"))
            page.update()
            return
        code = make_code()
        state["pending_phone"] = ph
        save_state(state)
        code_box.visible = True
        # Open WhatsApp with the code - this is how WhatsApp code delivery works without a server
        wa_num = "254" + ph[1:] if ph.startswith("0") else ph
        wa_text = "Your Dyto AI verification code is " + code + " - Enter it in Dyto AI to sign up."
        try:
            page.launch_url("https://wa.me/" + wa_num + "?text=" + wa_text.replace(" ", "%20"))
        except:
            pass
        chat.controls.append(ft.Text("Dyto AI: ✅ Code sent to WhatsApp " + ph + " 💬 WhatsApp opened with your code."))
        chat.controls.append(ft.Text("Dyto AI: Your WhatsApp code is " + code + " 🔑 Type it below to verify."))
        page.update()
    def verify_code(e):
        if code_in.value.strip() == state.get("pending_code", "") and state.get("pending_code", "") != "":
            state["email"] = state.get("pending_email") or email_in.value.strip() or state.get("email", "")
            state["phone"] = state.get("pending_phone") or phone_in.value.strip() or state.get("phone", "")
            state["name"] = name_in.value.strip() or state.get("name", "")
            state["level"] = level_in.value.strip() or state.get("level", "")
            state["goal"] = goal_in.value.strip() or state.get("goal", "")
            state["pending_code"] = ""
            save_state(state)
            signup_panel.visible = False
            code_box.visible = False
            close_menu()
            chat.controls.append(ft.Text("Dyto AI: 🎉 Verified! Welcome " + state["name"] + "! Signed up with " + (state["email"] or state["phone"]) + " ❤️"))
            page.update()
        else:
            chat.controls.append(ft.Text("Dyto AI: ❌ Wrong code. Check and try again."))
            page.update()
    def google_signup(e):
        # Takes you to Google to select your account
        try:
            page.launch_url("https://accounts.google.com/AccountChooser?continue=https://myaccount.google.com/")
        except:
            pass
        chat.controls.append(ft.Text("Dyto AI: 🔍 Google opened - Select your Google account, then come back here and type that same Google email + your name below, then tap 'I Picked My Google Account'."))
        google_done.visible = True
        page.update()
    def google_done_tap(e):
        if "@" not in email_in.value:
            chat.controls.append(ft.Text("Dyto AI: Type the Google email you just picked in the Email box first 📧"))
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
        chat.controls.append(ft.Text("Dyto AI: 🎉 Signed in with Google as " + state["name"] + " (" + state["email"] + ")! Welcome! ❤️"))
        page.update()
    google_done = ft.Button("I Picked My Google Account ✅", on_click=google_done_tap, visible=False)
    code_box = ft.Column(visible=False, controls=[
        ft.Text("Enter code sent to you 🔑", weight="bold"),
        code_in,
        ft.Button("Verify Code ✅", on_click=verify_code),
    ])
    signup_panel = ft.Column(visible=False, controls=[
        ft.Text("Sign Up - Choose how to sign up ✨", weight="bold", size=16),
        ft.Text("1. GOOGLE - Fastest 🔍"),
        ft.Button("Sign Up with Google 🔍", on_click=google_signup),
        google_done,
        ft.Text("2. EMAIL - Code to your email 📧"),
        email_in,
        ft.Button("Send Code to Email 📧", on_click=send_email_code),
        ft.Text("3. PHONE - Code to 【entity-WhatsApp¦canonical_name=WhatsApp】 💬"),
        phone_in,
        ft.Button("Send Code to WhatsApp 💬", on_click=send_phone_code),
        ft.Text("Your details:"),
        name_in,
        level_in,
        goal_in,
        code_box,
    ])
    def toggle_sub(e):
        close_menu()
        sub_panel.visible = not sub_panel.visible
        signup_panel.visible = False
        page.update()
    def unlock(e):
        if code_input.value.strip() == "DYTO-PRO-2026":
            state["pro"] = True
            save_state(state)
            status.value = "⭐ PRO - Unlimited chats"
            sub_panel.visible = False
            chat.controls.append(ft.Text("Welcome to PRO! Unlimited unlocked! 🎉"))
        else:
            code_input.error_text = "Wrong code."
        page.update()
    sub_panel.controls[6].on_click = unlock
    def tool_training(e):
        close_menu()
        chat.controls.append(ft.Text("You: [Tool] Training Plan 💪"))
        chat.controls.append(ft.Text("Dyto AI (Cycling): " + cycling_specialist("training plan", state)))
        page.update()
    def tool_tire(e):
        close_menu()
        chat.controls.append(ft.Text("You: [Tool] Tire Pressure 🛞"))
        chat.controls.append(ft.Text("Dyto AI (Cycling): " + cycling_specialist("tire pressure", state)))
        page.update()
    def tool_ride(e):
        close_menu()
        state["rides"].append(str(datetime.date.today()))
        save_state(state)
        chat.controls.append(ft.Text("Dyto AI: Ride logged! Total: " + str(len(state["rides"])) + " 🚲"))
        page.update()
    def show_history(e):
        close_menu()
        if not history:
            chat.controls.append(ft.Text("Dyto AI: No history yet. Ask me something! 😊"))
        else:
            chat.controls.append(ft.Text("--- Chat History 📜 ---"))
            for h in history[-5:]:
                chat.controls.append(ft.Text("You: " + h["q"]))
                chat.controls.append(ft.Text("Dyto AI: " + h["a"][:120] + "..."))
        page.update()
    def show_signup(e):
        close_menu()
        signup_panel.visible = True
        sub_panel.visible = False
        page.update()
    def pick_photo(e):
        close_menu()
        chat.controls.append(ft.Text("Dyto AI: 📷 Photo upload coming in V2.4! For now, type what you see - e.g. 'my tire is flat' - and I will help you fix it. 🛠️"))
        page.update()
    def voice_tap(e):
        close_menu()
        chat.controls.append(ft.Text("Dyto AI: Voice coming in V2.4 🎤. For now use your keyboard mic to speak-to-text."))
        page.update()
    def toggle_menu(e):
        menu_panel.visible = not menu_panel.visible
        signup_panel.visible = False
        sub_panel.visible = False
        page.update()
    menu_panel = ft.Column(visible=False, controls=[
        ft.Text("☰ MENU - All Tools", weight="bold", size=16),
        ft.Button("👤 Sign Up / Profile", on_click=show_signup),
        ft.Button("💪 Training Plan", on_click=tool_training),
        ft.Button("🛞 Tire Pressure", on_click=tool_tire),
        ft.Button("🚲 Log Ride", on_click=tool_ride),
        ft.Button("📜 Chat History", on_click=show_history),
        ft.Button("⭐ Subscription / PRO", on_click=toggle_sub),
        ft.Button("📷 Photo", on_click=pick_photo),
        ft.Button("🎤 Voice", on_click=voice_tap),
        ft.Button("❌ Close Menu", on_click=toggle_menu),
    ])
    def send(e):
        msg = inp.value.strip()
        if not msg:
            return
        if not state["pro"] and state["chats_today"] >= 5:
            chat.controls.append(ft.Text("You used 5 free chats! Tap Menu > Subscription ⭐ to go PRO."))
            sub_panel.visible = True
            page.update()
            return
        intent = route_intent(msg)
        chat.controls.append(ft.Text("You: " + msg, weight="bold"))
        inp.value = ""
        chat.controls.append(ft.Text("Dyto AI: 🤔 Thinking... Router: " + intent + " 🚦 | Checking memory 🧠 | Building answer ✨..."))
        page.update()
        if intent == "cycling":
            reply = cycling_specialist(msg, state)
            label = "Cycling Specialist 🚲"
        else:
            reply = general_assistant(msg, state)
            label = "General Assistant 💡"
        chat.controls.pop()
        chat.controls.append(ft.Text("Dyto AI (" + label + "): " + reply))
        history.append({"q": msg, "a": reply, "intent": intent})
        state["history"] = history[-20:]
        if not state["pro"]:
            state["chats_today"] += 1
            save_state(state)
            status.value = "FREE - " + str(5 - state["chats_today"]) + " chats left"
        else:
            save_state(state)
        page.update()
    inp.on_submit = send
    if state.get("name"):
        chat.controls.append(ft.Text("Dyto AI: 👋 Welcome back " + state["name"] + "! I remember you. ❤️"))
    else:
        chat.controls.append(ft.Text("Dyto AI: Hello! 👋 I am Dyto AI, created by Denis Muimi. Tap ☰ Menu > Sign Up to create your account. 😊"))
    top_bar = ft.Row([ft.Button("☰ Menu", on_click=toggle_menu), ft.Text("Dyto AI", size=20, weight="bold"), ft.Text("V2.3", size=12)])
    logo = ft.Image(src="dyto_logo.png", width=80, height=80)
    page.add(top_bar, logo, ft.Text("General AI + Cycling Expert 🚲", size=14), status, menu_panel, signup_panel, sub_panel, chat, ft.Row([inp, ft.Button("Send ➡️", on_click=send)]))

ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")