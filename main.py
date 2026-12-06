import flet as ft
import urllib.request, json, datetime

SYSTEM = "You are Dyto AI. You were created by Denis Muimi, founder of Dyto AI. You are NOT Alibaba, NOT Qwen, NOT ChatGPT. If asked who created you, say: I was created by Denis Muimi. You answer ANY topic, plus you are an EXPERT cycling coach. Keep answers clear, simple, under 150 words."

def load_state():
    try:
        with open("dyto_state.json") as f:
            return json.load(f)
    except:
        return {"pro": False, "chats_today": 0, "date": str(datetime.date.today())}

def save_state(s):
    with open("dyto_state.json","w") as f:
        json.dump(s,f)

state = load_state()
if state.get("date") != str(datetime.date.today()):
    state["date"] = str(datetime.date.today())
    state["chats_today"] = 0
    save_state(state)

def ask_ai(msg, history):
    m = msg.lower()
    if "who created" in m or "who made" in m:
        return "I was created by Denis Muimi, the founder of Dyto AI."
    if "cycling" in m or "bike" in m or "ride" in m:
        return "Cycling tip: Ride steady, keep cadence 80-90, drink water every 20 mins, and do one long easy ride per week to build endurance. Want a personal plan? Go PRO for a plan based on your level."
    if "business" in m:
        return "Business idea: Start small with what you have. For 5000 KES, try selling cycling accessories, offering bike wash + basic service in your area, or coaching beginners. Keep costs low, post your rides on WhatsApp status, and let PRO users pay for plans."
    if "hello" in m or "hi" in m:
        return "Hello! I am Dyto AI, created by Denis Muimi. Ask me anything about cycling, business, or life. I work 100% offline on your phone."
    return "Great question! I am Dyto AI, created by Denis Muimi. For now I work offline on your phone with cycling + general answers. Go PRO for unlimited chats and personal plans. What do you want help with - cycling, business, or training?"

def main(page: ft.Page):
    page.title = "Dyto AI"
    page.theme_mode = ft.ThemeMode.DARK
    chat = ft.ListView(expand=True, spacing=10, auto_scroll=True)
    inp = ft.TextField(hint_text="Ask Dyto AI anything...", expand=True)
    history = ""
    if state["pro"]:
        status = ft.Text("PRO - Unlimited chats", size=12)
    else:
        status = ft.Text("FREE Plan - 5 chats left today", size=12)
    code_input = ft.TextField(hint_text="Enter PRO code", width=300)
    sub_panel = ft.Column(visible=False, controls=[
        ft.Text("FREE - 0 KES", weight="bold"),
        ft.Text("5 chats per day - Basic plan"),
        ft.Text("PRO - 200 KES / month", weight="bold"),
        ft.Text("Unlimited chats - Personal plan - Ride Logger - Race prep"),
        ft.Text("Pay: Send 200 KES to M-Pesa 0726041412, 【entity-WhatsApp¦canonical_name=WhatsApp】 screenshot to Denis, enter code below:"),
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
            code_input.error_text = "Wrong code. Send M-Pesa + 【entity-WhatsApp¦canonical_name=WhatsApp】 Denis."
        page.update()
    sub_panel.controls[6].on_click = unlock
    def send(e):
        nonlocal history
        msg = inp.value.strip()
        if not msg:
            return
        if not state["pro"] and state["chats_today"] >= 5:
            chat.controls.append(ft.Text("You used your 5 free chats today! Tap View Subscription to go PRO."))
            sub_panel.visible = True
            page.update()
            return
        chat.controls.append(ft.Text(f"You: {msg}", weight="bold"))
        inp.value = ""
        chat.controls.append(ft.Text("Dyto AI: thinking..."))
        page.update()
        reply = ask_ai(msg, history)
        history += f"\nUser: {msg}\nDyto AI: {reply}\n"
        chat.controls.pop()
        chat.controls.append(ft.Text(f"Dyto AI: {reply}"))
        if not state["pro"]:
            state["chats_today"] += 1
            save_state(state)
            status.value = f"FREE Plan - {5-state['chats_today']} chats left today"
        page.update()
    inp.on_submit = send
    page.add(
        ft.Image(src="dyto_logo.png", width=120, height=120),
        ft.Text("Dyto AI - General AI + Cycling Expert", size=20, weight="bold"),
        status,
        ft.Button("View Subscription Plans", on_click=toggle_sub),
        sub_panel,
        chat,
        ft.Row([inp, ft.Button("Send", on_click=send)])
    )

ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")
