import flet as ft
import json, datetime

def load_state():
    try:
        with open("dyto_state.json") as f:
            return json.load(f)
    except:
        return {"pro": False, "chats_today": 0, "date": str(datetime.date.today()), "name": "", "email": "", "level": "", "goal": "", "rides": [], "history": []}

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
    chat = ft.ListView(expand=True, spacing=10, auto_scroll=True, height=380)
    inp = ft.TextField(hint_text="Ask Dyto AI anything... 😊", expand=True)
    history = state.get("history", [])
    if state["pro"]:
        status = ft.Text("⭐ PRO - Unlimited chats", size=12)
    else:
        status = ft.Text("FREE - " + str(5 - state["chats_today"]) + " chats left", size=12)
    email_in = ft.TextField(hint_text="Email address 📧", width=320)
    name_in = ft.TextField(hint_text="Your name", value=state.get("name", ""), width=320)
    level_in = ft.TextField(hint_text="Level: beginner / intermediate / racing", value=state.get("level", ""), width=320)
    goal_in = ft.TextField(hint_text="Goal", value=state.get("goal", ""), width=320)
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
    signup_panel = ft.Column(visible=False, controls=[
        ft.Text("Sign Up - Create your Dyto AI account ✨", weight="bold"),
        email_in,
        name_in,
        level_in,
        goal_in,
        ft.Button("Sign Up with Email 📧"),
        ft.Button("Sign Up with Google (G) 🔍"),
    ])
    def close_menu():
        menu_panel.visible = False
        page.update()
    def do_signup_email(e):
        if "@" not in email_in.value:
            chat.controls.append(ft.Text("Dyto AI: Please enter a valid email 📧"))
            page.update()
            return
        state["email"] = email_in.value.strip()
        state["name"] = name_in.value.strip()
        state["level"] = level_in.value.strip()
        state["goal"] = goal_in.value.strip()
        save_state(state)
        signup_panel.visible = False
        close_menu()
        chat.controls.append(ft.Text("Dyto AI: Welcome " + state["name"] + "! Signed up with " + state["email"] + " ❤️"))
        page.update()
    def do_signup_google(e):
        state["email"] = "google-user@gmail.com"
        state["name"] = name_in.value.strip() or "Google User"
        save_state(state)
        signup_panel.visible = False
        close_menu()
        chat.controls.append(ft.Text("Dyto AI: Signed in with Google as " + state["name"] + "! Welcome! 🎉"))
        page.update()
    signup_panel.controls[5].on_click = do_signup_email
    signup_panel.controls[6].on_click = do_signup_google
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
        chat.controls.append(ft.Text("Dyto AI: 📷 Photo upload coming in V2.3! For now, type what you see - e.g. 'my tire is flat' - and I will help you fix it. 🛠️"))
        page.update()
    def voice_tap(e):
        close_menu()
        chat.controls.append(ft.Text("Dyto AI: Voice coming in V2.3 🎤. For now use your keyboard mic to speak-to-text."))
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
        chat.controls.append(ft.Text("Dyto AI: Hello! 👋 I am Dyto AI, created by Denis Muimi. Tap ☰ Menu to see all tools. 😊"))
    top_bar = ft.Row([ft.Button("☰ Menu", on_click=toggle_menu), ft.Text("Dyto AI", size=20, weight="bold"), ft.Text("V2.2", size=12)])
    logo = ft.Image(src="dyto_logo.png", width=80, height=80)
    page.add(top_bar, logo, ft.Text("General AI + Cycling Expert 🚲", size=14), status, menu_panel, signup_panel, sub_panel, chat, ft.Row([inp, ft.Button("Send ➡️", on_click=send)]))

ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")