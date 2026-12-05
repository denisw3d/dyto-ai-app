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
    try:
        full = SYSTEM + "\nChat:\n" + history + "\nUser: " + msg + "\nDyto AI:"
        data = json.dumps({"model": "qwen2.5:0.5b", "prompt": full, "stream": False}).encode()
        req = urllib.request.Request("http://127.0.0.1:11434/api/generate", data=data, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=90) as r:
            return json.loads(r.read().decode()).get("response","").strip()
    except:
        return "Ollama is not running. Run: ollama serve in another Terminal."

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
        ft.Text("Pay: Send 200 KES to M-Pesa, 【entity-WhatsApp¦canonical_name=WhatsApp】 screenshot to Denis, enter code below:"),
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
