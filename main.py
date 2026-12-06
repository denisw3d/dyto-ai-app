
import flet as ft
import json, datetime, os

# ============ 1. MEMORY ============
# Dyto AI remembers you - like GPT-5 memory
def load_state():
    try:
        with open("dyto_state.json") as f:
            return json.load(f)
    except:
        return {"pro": False, "chats_today": 0, "date": str(datetime.date.today()),
                "name": "", "level": "", "goal": "", "bike": "", "rides": [], "history": []}

def save_state(s):
    try:
        with open("dyto_state.json","w") as f:
            json.dump(s,f)
    except:
        pass

state = load_state()
if state.get("date") != str(datetime.date.today()):
    state["date"] = str(datetime.date.today())
    state["chats_today"] = 0
    save_state(state)

# ============ INTENT ROUTER ============
# Decides: General Assistant or Cycling Specialist?
def route_intent(msg):
    m = msg.lower()
    cycling_words = ["bike","bicycle","cycling","cycle","ride","cadence","gear","chain","tire","tyre","brake","pedal","race","training","watt","climb","saddle","helmet","flat"]
    if any(w in m for w in cycling_words):
        return "cycling"
    return "general"

# ============ 2. REASONING ============
# Step-by-step thinking, like GPT-5
def think_steps(intent, msg):
    if intent == "cycling":
        return ["1. I see this is a cycling question", "2. Checking your level + goal from memory", "3. Building a practical cycling answer for you"]
    return ["1. I see this is a general question", "2. Checking what you asked", "3. Building a clear, simple answer"]

# ============ GENERAL ASSISTANT MODULE ============
def general_assistant(msg, state):
    m = msg.lower()
    name = state.get("name") or "friend"
    if "who created" in m or "who made" in m:
        return "I was created by Denis Muimi, the founder of Dyto AI."
    if "who am i" in m or "my name" in m:
        if state.get("name"):
            return f"You are {state['name']}, level {state.get('level','')} - goal: {state.get('goal','')}. I remember you!"
        return "I don't know your name yet. Tap Profile and tell me your name, level and goal, and I will remember you."
    if "business" in m:
        return f"Business idea for you, {name}: Start small. For 5000 KES, try bike wash + basic service, selling accessories, or coaching beginners in your area. Post rides on WhatsApp status. Keep costs low. Want a full plan? Go PRO."
    if "hello" in m or "hi" in m:
        return f"Hello {name}! I am Dyto AI, created by Denis Muimi. Ask me anything - cycling or general. I remember your profile and your chats."
    return f"Great question, {name}! I am Dyto AI. For general topics I give clear, simple, practical answers. Try: 'Give me a business idea', 'Explain photosynthesis', or switch to cycling: 'Give me a training plan'."

# ============ CYCLING SPECIALIST MODULE ============
def cycling_specialist(msg, state):
    m = msg.lower()
    level = state.get("level") or "beginner"
    goal = state.get("goal") or "get fitter"
    if "training" in m or "plan" in m or "workout" in m:
        return f"Your {level} Training Plan (Goal: {goal}):\nMon: Easy ride 45 min, cadence 80-90\nTue: Rest / Stretch\nWed: Intervals: 5x2 min hard, 2 min easy\nThu: Easy ride 40 min\nFri: Rest\nSat: Long ride 90 min easy\nSun: Rest. Drink water every 20 mins. Go PRO for a 4-week personal plan."
    if "tire" in m or "tyre" in m or "pressure" in m:
        return "Tire pressure: Road bike 80-100 PSI, Hybrid 50-70 PSI, MTB 25-35 PSI. Check before every ride. Low pressure = slow + punctures. High pressure = harsh ride."
    if "flat" in m or "puncture" in m:
        return "Flat tire fix: 1. Remove wheel 2. Remove tire with levers 3. Check inside tire for thorn/glass 4. Replace tube 5. Pump + check. Always carry spare tube + pump + levers."
    if "chain" in m or "maintenance" in m or "service" in m:
        return "Weekly maintenance: Clean chain with rag, lube chain (1 drop per link), check brakes, check tire pressure, tighten bolts. Monthly: Check chain wear, check cables, wash bike."
    if "race" in m or "competition" in m:
        return f"Race prep for {level}: 2 weeks before - taper, sleep well, carb load day before. Race day: Eat 2-3h before, drink early, start steady, don't sprint early. Finish strong. Want a race plan? Go PRO."
    return f"Cycling Specialist: You are {level}, goal {goal}. Tip: Ride steady, cadence 80-90, drink every 20 mins, one long easy ride per week builds endurance. Ask me: 'training plan', 'tire pressure', 'flat tire fix', 'race prep'."

# ============ MAIN APP ============
def main(page: ft.Page):
    page.title = "Dyto AI"
    page.theme_mode = ft.ThemeMode.DARK
    chat = ft.ListView(expand=True, spacing=10, auto_scroll=True)
    inp = ft.TextField(hint_text="Ask Dyto AI anything...", expand=True)
    history = state.get("history", [])

    if state["pro"]:
        status = ft.Text("PRO - Unlimited chats", size=12)
    else:
        status = ft.Text(f"FREE Plan - {5-state['chats_today']} chats left today", size=12)

    # --- Profile / Memory Panel (Feature 1) ---
    name_in = ft.TextField(hint_text="Your name", value=state.get("name",""), width=200)
    level_in = ft.TextField(hint_text="Level: beginner / intermediate / racing", value=state.get("level",""), width=280)
    goal_in = ft.TextField(hint_text="Goal: e.g. get fitter, race", value=state.get("goal",""), width=280)
    def save_profile(e):
        state["name"] = name_in.value.strip()
        state["level"] = level_in.value.strip()
        state["goal"] = goal_in.value.strip()
        save_state(state)
        chat.controls.append(ft.Text(f"Dyto AI: Saved! Welcome {state['name']}, I will remember your level {state['level']} and goal {state['goal']}." ))
        page.update()
    profile_panel = ft.Column(visible=False, controls=[
        ft.Text("My Profile - Dyto AI remembers you", weight="bold"),
        name_in, level_in, goal_in,
        ft.Button("Save Profile", on_click=save_profile)
    ])
    def toggle_profile(e):
        profile_panel.visible = not profile_panel.visible
        page.update()

    # --- Subscription Panel ---
    code_input = ft.TextField(hint_text="Enter PRO code", width=300)
    sub_panel = ft.Column(visible=False, controls=[
        ft.Text("FREE - 0 KES", weight="bold"),
        ft.Text("5 chats per day - Basic plan"),
        ft.Text("PRO - 200 KES / month", weight="bold"),
        ft.Text("Unlimited chats - Personal plan - Ride Logger - Race prep"),
        ft.Text("Pay: Send 200 KES to M-Pesa 0726041412, WhatsApp screenshot to Denis, enter code below:"),
        code_input,
        ft.Button("Unlock PRO")
    ])
    def toggle_sub(e):
        sub_panel.visible = not sub_panel.visible
        page.update()
    def unlock(e):
        if code_input.value.strip() == "DYTO-PRO-2026":
            state["pro"] = True
            save_state(state)
            status.value = "PRO - Unlimited chats"
            sub_panel.visible = False
            chat.controls.append(ft.Text("Welcome to PRO! Unlimited unlocked."))
        else:
            code_input.error_text = "Wrong code. Send M-Pesa + WhatsApp Denis."
        page.update()
    sub_panel.controls[6].on_click = unlock

    # --- 4. TOOLS ---
    def tool_training(e):
        msg = "Give me a training plan"
        intent = "cycling"
        reply = cycling_specialist(msg, state)
        chat.controls.append(ft.Text(f"You: [Tool] Training Plan"))
        chat.controls.append(ft.Text(f"Dyto AI (Cycling Specialist): {reply}"))
        page.update()
    def tool_tire(e):
        chat.controls.append(ft.Text("You: [Tool] Tire Pressure"))
        chat.controls.append(ft.Text(f"Dyto AI (Cycling Specialist): {cycling_specialist('tire pressure', state)}"))
        page.update()
    def tool_ride(e):
        state["rides"].append(str(datetime.date.today()))
        save_state(state)
        chat.controls.append(ft.Text(f"Dyto AI: Ride logged for today! Total rides logged: {len(state['rides'])}"))
        page.update()
    tools_panel = ft.Column(visible=False, controls=[
        ft.Text("Tools - Like GPT-5 Tools", weight="bold"),
        ft.Row([ft.Button("Training Plan", on_click=tool_training), ft.Button("Tire Pressure", on_click=tool_tire), ft.Button("Log Today's Ride", on_click=tool_ride)])
    ])
    def toggle_tools(e):
        tools_panel.visible = not tools_panel.visible
        page.update()

    # --- 3. VOICE + PHOTO (Placeholders for now, full native in V2.1) ---
    # Photo picker
    def on_photo_result(e):
        if e.files:
            chat.controls.append(ft.Text(f"You: [Photo] {e.files[0].name}"))
            chat.controls.append(ft.Text("Dyto AI (Cycling Specialist): I see your photo. If it's a flat tire, check for thorn/glass inside tire. If it's your chain, clean + lube it. If it's your bike, check brakes + tire pressure before riding. Send a clearer photo + tell me what's wrong for a specific fix."))
            page.update()
    picker = ft.FilePicker(on_result=on_photo_result)
    page.overlay.append(picker)
    def pick_photo(e):
        picker.pick_files(allow_multiple=False)
    def voice_tap(e):
        chat.controls.append(ft.Text("Dyto AI: Voice is coming in V2.1. For now, type your question - I will answer with the same brain. Tap the mic in your keyboard to speak-to-text."))
        page.update()

    # --- SEND / ROUTER ---
    def send(e):
        msg = inp.value.strip()
        if not msg:
            return
        if not state["pro"] and state["chats_today"] >= 5:
            chat.controls.append(ft.Text("You used your 5 free chats today! Tap View Subscription to go PRO."))
            sub_panel.visible = True
            page.update()
            return
        # Intent Router
        intent = route_intent(msg)
        steps = think_steps(intent, msg)
        chat.controls.append(ft.Text(f"You: {msg}", weight="bold"))
        inp.value = ""
        # 2. Reasoning - show thinking steps
        chat.controls.append(ft.Text(f"Dyto AI: Thinking... {' | '.join(steps)}"))
        page.update()
        if intent == "cycling":
            reply = cycling_specialist(msg, state)
            label = "Cycling Specialist"
        else:
            reply = general_assistant(msg, state)
            label = "General Assistant"
        chat.controls.pop()
        chat.controls.append(ft.Text(f"Dyto AI ({label}): {reply}"))
        history.append({"q": msg, "a": reply, "intent": intent})
        state["history"] = history[-20:]
        if not state["pro"]:
            state["chats_today"] += 1
            save_state(state)
            status.value = f"FREE Plan - {5-state['chats_today']} chats left today"
        else:
            save_state(state)
        page.update()
    inp.on_submit = send

    # Welcome back with memory
    if state.get("name"):
        chat.controls.append(ft.Text(f"Dyto AI: Welcome back {state['name']}! I remember you - Level: {state.get('level','')} Goal: {state.get('goal','')}. Ask me anything."))
    else:
        chat.controls.append(ft.Text("Dyto AI: Hello! I am Dyto AI, created by Denis Muimi. Tap Profile to tell me your name + level, so I can remember you."))

    page.add(
        ft.Image(src="dyto_logo.png", width=120, height=120),
        ft.Text("Dyto AI - General AI + Cycling Expert", size=20, weight="bold"),
        status,
        ft.Row([
            ft.Button("View Subscription Plans", on_click=toggle_sub),
            ft.Button("My Profile (Memory)", on_click=toggle_profile),
            ft.Button("Tools", on_click=toggle_tools),
        ]),
        ft.Row([
            ft.Button("📷 Photo", on_click=pick_photo),
            ft.Button("🎤 Voice", on_click=voice_tap),
        ]),
        sub_panel,
        profile_panel,
        tools_panel,
        chat,
        ft.Row([inp, ft.Button("Send", on_click=send)])
    )

ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")