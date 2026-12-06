
import flet as ft
import json, datetime

def load_state():
    try:
        with open("dyto_state.json") as f:
            return json.load(f)
    except:
        return {"pro": False, "chats_today": 0, "date": str(datetime.date.today()),
                "name": "", "email": "", "level": "", "goal": "", "rides": [], "history": []}
def save_state(s):
    try:
        with open("dyto_state.json","w") as f: json.dump(s,f)
    except: pass

state = load_state()
if state.get("date") != str(datetime.date.today()):
    state["date"] = str(datetime.date.today()); state["chats_today"] = 0; save_state(state)

def route_intent(msg):
    m = msg.lower()
    cycling = ["bike","bicycle","cycling","cycle","ride","cadence","gear","chain","tire","tyre","brake","pedal","race","training","watt","climb","saddle","helmet","flat"]
    return "cycling" if any(w in m for w in cycling) else "general"

def general_assistant(msg, state):
    m = msg.lower()
    name = state.get("name") or "friend"
    if "who created" in m or "who made" in m:
        return "✨ I was created by Denis Muimi, the founder of Dyto AI. 🚲"
    if "who am i" in m:
        return f"👤 You are {state.get('name','')} - {state.get('email','')} - Level {state.get('level','')} 🎯 Goal {state.get('goal','')}." if state.get("name") else "👤 I don't know you yet. Tap ☰ Menu > Sign Up to tell me who you are, and I will remember you! 😊"
    if "business" in m:
        return f"💡 Business idea for you, {name}: Start small! 🚀 For 5000 KES, try bike wash + basic service 🧽, selling accessories 🛒, or coaching beginners 🚲. Post rides on WhatsApp status 📱. Keep costs low 💰. Go PRO ⭐ for a full plan!"
    if "hello" in m or "hi" in m:
        return f"👋 Hello {name}! 😊 I am Dyto AI, created by Denis Muimi. Ask me anything - cycling 🚲 or general 💡. I remember your profile and chats! ❤️"
    return f"🤔 Great question, {name}! ✨ I am Dyto AI. For general topics I give clear, simple, practical answers 💡. Try: 'Give me a business idea 💰', 'Explain photosynthesis 🌱', or switch to cycling: 'Give me a training plan 💪🚲'."

 def cycling_specialist(msg, state):
    m = msg.lower()
    level = state.get("level") or "beginner"; goal = state.get("goal") or "get fitter"
    if "training" in m or "plan" in m:
        return f"💪🚲 Your {level} Training Plan (Goal: {goal} 🎯):\n📅 Mon: Easy ride 45 min, cadence 80-90 🔄\n📅 Wed: Intervals: 5x2 min hard 🔥, 2 min easy 😌\n📅 Sat: Long ride 90 min easy 🌿\n💧 Drink water every 20 mins! Go PRO ⭐ for a 4-week personal plan!"
    if "tire" in m or "tyre" in m or "pressure" in m:
        return "🛞 Tire pressure: Road bike 80-100 PSI [STRIPPED 3 bytes] road, Hybrid 50-70 PSI, MTB 25-35 PSI ⛰️. Check before every ride ✅. Low = slow + punctures 😖. High = harsh ride 😬."
    if "flat" in m:
        return "😖 Flat tire fix 🛠️: 1. Remove wheel ⚙️ 2. Check inside tire for thorn 🌵 3. Replace tube 🔄 4. Pump 💨 5. Check ✅. Always carry spare tube + pump + levers! 🎒"
    if "chain" in m or "maintenance" in m:
        return "🔧 Weekly maintenance: 🧹 Clean chain, 💧 Lube 1 drop per link, 🛑 Check brakes, 🛞 Check tire pressure, 🔩 Tighten bolts. Your bike will love you! ❤️🚲"
    if "race" in m:
        return f"🏆 Race prep for {level}: 😴 Sleep well, 🍝 Carb load day before, 🍌 Eat 2-3h before race, 💧 Drink early, 🚀 Start steady, don't sprint early! Finish strong! 💪🔥 Want a race plan? Go PRO ⭐"
    return f"🚲 Cycling Specialist: You are {level} 🎯, goal {goal}. Tip: Ride steady, cadence 80-90 🔄, drink every 20 mins 💧, one long easy ride per week builds endurance 🌿. Ask me: 'training plan 💪', 'tire pressure 🛞', 'flat tire fix 🛠️', 'race prep 🏆'."

def main(page: ft.Page):
    page.title = "Dyto AI"
    page.theme_mode = ft.ThemeMode.DARK
    # Fix red patch: no overflow, safe image
    chat = ft.ListView(expand=True, spacing=10, auto_scroll=True)
    inp = ft.TextField(hint_text="Ask Dyto AI anything...", expand=True)
    history = state.get("history", [])
    if state["pro"]: status = ft.Text("PRO - Unlimited chats", size=12)
    else: status = ft.Text(f"FREE - {5-state['chats_today']} chats left", size=12)

    # --- Sign Up Panel (Email / Google) ---
    email_in = ft.TextField(hint_text="Email address", width=300)
    name_in = ft.TextField(hint_text="Your name", value=state.get("name",""), width=300)
    level_in = ft.TextField(hint_text="Level: beginner / intermediate / racing", value=state.get("level",""), width=300)
    goal_in = ft.TextField(hint_text="Goal", value=state.get("goal",""), width=300)
    def do_signup_email(e):
        if "@" not in email_in.value:
            chat.controls.append(ft.Text("Dyto AI: Please enter a valid email.")); page.update(); return
        state["email"] = email_in.value.strip(); state["name"] = name_in.value.strip(); state["level"] = level_in.value.strip(); state["goal"] = goal_in.value.strip()
        save_state(state); drawer.open = False
        chat.controls.append(ft.Text(f"Dyto AI: Welcome {state['name']}! Signed up with {state['email']}. I will remember you.")); page.update()
    def do_signup_google(e):
        # Google Sign-Up simulation - in real Play Store build this uses Google Sign-In
        state["email"] = "google-user@gmail.com"; state["name"] = name_in.value.strip() or "Google User"
        save_state(state); drawer.open = False
        chat.controls.append(ft.Text(f"Dyto AI: Signed in with Google as {state['name']}! Welcome.")); page.update()
    signup_panel = ft.Column(controls=[
        ft.Text("Sign Up - Create your Dyto AI account", weight="bold"),
        email_in, name_in, level_in, goal_in,
        ft.Button("Sign Up with Email", on_click=do_signup_email),
        ft.Button("Sign Up with Google (G)", on_click=do_signup_google),
        ft.Text("Your email stays on your phone only. No password needed for V2.1.", size=11)
    ])

    # --- Subscription Panel ---
    code_input = ft.TextField(hint_text="Enter PRO code", width=300)
    sub_panel = ft.Column(visible=False, controls=[
        ft.Text("FREE - 0 KES", weight="bold"), ft.Text("5 chats per day"),
        ft.Text("PRO - 200 KES / month", weight="bold"), ft.Text("Unlimited - Personal plan - Ride Logger - Race prep"),
        ft.Text("Pay: Send 200 KES to M-Pesa 0726041412, WhatsApp screenshot to Denis, enter code:"),
        code_input, ft.Button("Unlock PRO")
    ])
    def toggle_sub(e):
        sub_panel.visible = not sub_panel.visible; page.update()
    def unlock(e):
        if code_input.value.strip() == "DYTO-PRO-2026":
            state["pro"] = True; save_state(state); status.value = "PRO - Unlimited chats"; sub_panel.visible = False
            chat.controls.append(ft.Text("Welcome to PRO!"))
        else: code_input.error_text = "Wrong code."
        page.update()
    sub_panel.controls[6].on_click = unlock

    # --- Tools + History (in Drawer) ---
    def tool_training(e):
        drawer.open = False; chat.controls.append(ft.Text("You: [Tool] Training Plan")); chat.controls.append(ft.Text(f"Dyto AI (Cycling): {cycling_specialist('training plan', state)}")); page.update()
    def tool_tire(e):
        drawer.open = False; chat.controls.append(ft.Text("You: [Tool] Tire Pressure")); chat.controls.append(ft.Text(f"Dyto AI (Cycling): {cycling_specialist('tire pressure', state)}")); page.update()
    def tool_ride(e):
        drawer.open = False; state["rides"].append(str(datetime.date.today())); save_state(state); chat.controls.append(ft.Text(f"Dyto AI: Ride logged! Total: {len(state['rides'])}")); page.update()
    def show_history(e):
        drawer.open = False
        if not history: chat.controls.append(ft.Text("Dyto AI: No chat history yet. Ask me something!"))
        else:
            chat.controls.append(ft.Text("--- Chat History ---"))
            for h in history[-5:]: chat.controls.append(ft.Text(f"You: {h['q']}\nDyto AI: {h['a'][:120]}..."))
        page.update()

    # --- Drawer (Two-bar menu top-left) ---
    drawer = ft.NavigationDrawer(
        controls=[
            ft.NavigationDrawerDestination(icon="person", label="Sign Up / Profile"),
            ft.NavigationDrawerDestination(icon="build", label="Tools"),
            ft.NavigationDrawerDestination(icon="history", label="Chat History"),
            ft.NavigationDrawerDestination(icon="star", label="Subscription"),
        ]
    )
    def on_drawer_change(e):
        idx = drawer.selected_index
        if idx == 0:
            drawer.open = False; signup_panel.visible = True; page.update()
        elif idx == 1:
            drawer.open = False; tool_training(None)
        elif idx == 2:
            show_history(None)
        elif idx == 3:
            drawer.open = False; sub_panel.visible = True; page.update()
    drawer.on_change = on_drawer_change
    def open_drawer(e):
        drawer.open = True; page.update()

    # --- Photo + Voice ---
    def on_photo_result(e):
        if e.files:
            chat.controls.append(ft.Text(f"You: [Photo] {e.files[0].name}"))
            chat.controls.append(ft.Text("Dyto AI (Cycling): I see your photo. If flat tire, check inside tire for thorn. If chain, clean + lube. Tell me what's wrong for a specific fix."))
            page.update()
    picker = ft.FilePicker(on_result=on_photo_result)
    page.overlay.append(picker)
    def pick_photo(e): picker.pick_files(allow_multiple=False)
    def voice_tap(e):
        chat.controls.append(ft.Text("Dyto AI: Voice coming in V2.2. For now use your keyboard mic to speak-to-text.")); page.update()

    # --- Send with Router + Reasoning ---
    def send(e):
        msg = inp.value.strip()
        if not msg: return
        if not state["pro"] and state["chats_today"] >= 5:
            chat.controls.append(ft.Text("You used 5 free chats today! Tap Menu > Subscription to go PRO.")); sub_panel.visible = True; page.update(); return
        intent = route_intent(msg)
        chat.controls.append(ft.Text(f"You: {msg}", weight="bold")); inp.value = ""
        chat.controls.append(ft.Text(f"Dyto AI: 🤔 Thinking... Router: {intent} 🚦 | Checking memory 🧠 | Building answer ✨...")); page.update()
        reply = cycling_specialist(msg, state) if intent=="cycling" else general_assistant(msg, state)
        label = "Cycling Specialist" if intent=="cycling" else "General Assistant"
        chat.controls.pop(); chat.controls.append(ft.Text(f"Dyto AI ({label}): {reply}"))
        history.append({"q": msg, "a": reply, "intent": intent}); state["history"] = history[-20:]
        if not state["pro"]: state["chats_today"] += 1; save_state(state); status.value = f"FREE - {5-state['chats_today']} chats left"
        else: save_state(state)
        page.update()
    inp.on_submit = send

    if state.get("name"): chat.controls.append(ft.Text(f"Dyto AI: 👋 Welcome back {state['name']}! I remember you. ❤️"))
    else: chat.controls.append(ft.Text("Dyto AI: Hello! I am Dyto AI. Tap ☰ Menu > Sign Up to create your account."))

    # Top bar with two-bar menu
    top_bar = ft.Row([
        ft.IconButton(icon="menu", on_click=open_drawer),
        ft.Text("Dyto AI", size=20, weight="bold"),
        ft.Text("V2.1", size=12),
    ])

    # Safe logo - no red patch if file missing
    try:
        logo = ft.Image(src="dyto_logo.png", width=100, height=100)
    except:
        logo = ft.Text("DYTO AI", size=24, weight="bold")

    page.add(
        drawer,
        top_bar,
        logo,
        ft.Text("General AI + Cycling Expert", size=14),
        status,
        ft.Row([ft.Button("View Subscription", on_click=toggle_sub), ft.Button("📷 Photo", on_click=pick_photo), ft.Button("🎤 Voice", on_click=voice_tap)]),
        signup_panel if not state.get("email") else ft.Text(f"Signed in as {state.get('email')} - {state.get('name')}"),
        sub_panel,
        chat,
        ft.Row([inp, ft.Button("Send", on_click=send)])
    )
    # Hide signup after sign up
    if state.get("email"):
        signup_panel.visible = False

ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")