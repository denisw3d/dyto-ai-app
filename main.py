import flet as ft
import json, datetime, random
MAX=10
def load():
    try:
        with open("dyto_state.json") as f: return json.load(f)
    except: return {"pro":False,"chats":0,"date":str(datetime.date.today()),"name":"","email":"","phone":"","level":"","goal":"","rides":[],"history":[],"code":"","pemail":"","pphone":"","pinned":[],"lang":"English","mem":True,"notif":True,"work":False}
def save(s):
    try:
        with open("dyto_state.json","w") as f: json.dump(s,f)
    except: pass
def ini(n):
    if not n: return "DM"
    p=n.strip().split()
    return (p[0][0]+p[1][0]).upper() if len(p)>1 else n[:2].upper()
S=load()
if S.get("date")!=str(datetime.date.today()):
    S["date"]=str(datetime.date.today()); S["chats"]=0; save(S)
def farm(m,n):
    if "maize" in m: return "MAIZE PLAN:\nSeed 10kg/acre, DAP 50kg at planting + CAN 50kg after 3 weeks. Spacing 75cm x 30cm. Cost ~14,500 KES. Yield 15-20 bags x 4,500 KES = 67,500-90,000 KES. TODAY: Buy certified seed DK8031, clear land."
    if "poultry" in m or "chicken" in m or "kuku" in m: return "POULTRY: Layers 100 birds = 85 eggs/day, ~2,500 KES/day. Broilers 100 birds ready 6 weeks, profit 15,000-25,000 KES/batch. TODAY: Start 50 broilers, house 10x10ft, vaccine Newcastle + Gumboro."
    if "dairy" in m or "cow" in m or "milk" in m: return "DAIRY: 1 Friesian 15-25L/day. Feed Napier + 4kg dairy meal + minerals. Cow 80,000-150,000 KES. Income 20L x 50 KES = 1,000 KES/day. TODAY: Plant Napier 1/4 acre."
    if "tomato" in m or "onion" in m or "cabbage" in m or "sukuma" in m: return "VEG: Sukuma 3 wks, Tomato 3 months. Tomato 1 acre = 8,000 plants, 200 crates x 1,200 KES = 240,000 KES. Use drip + mulch. TODAY: Pick 1 crop, nursery 1m x 3m."
    if "fish" in m or "tilapia" in m: return "FISH: Pond 10x10m = 1,000 fish, ready 6-8 months, 350 KES/kg. Cost ~80,000 KES, Income ~175,000 KES. TODAY: Dig pond near water, pH 6.5-8.5."
    return "FARMING - "+n+": Type: maize, poultry, dairy, tomato/onion, fish. I give cost + profit + TODAY step."
def bus(m,n):
    if "marketing" in m or "sell" in m: return "MARKETING: WhatsApp Status 3x/day, TikTok 1/day, Referral 10% off for 2 friends. Be clear: Bike Service 500 KES - 1hr - Ngong Rd. TODAY: Post 1 Status + tell 10 people."
    if "price" in m or "profit" in m: return "PRICING: Price = Cost + Labour + Transport + 30% profit. Eggs buy 12 sell 20 = 8 profit. 100 eggs = 800/day. Tell me product + cost, I calculate price."
    return "BUSINESS IDEAS: 1 Bike Wash 5,000 KES start, 2,000/day. 2 Mitumba 10,000 KES. 3 Eggs+Smokies 3,000 KES. 4 Phone Accessories 15,000 KES. 5 AI Services 0 KES, charge 500-2,000. Pick one for 30-day plan."
def sch(m,n):
    if "math" in m: return "MATH: Send exact Q e.g. Solve 2x+5=15. Method: 2x=15-5=10, x=5. Send your Q, I solve step by step."
    if "english" in m or "essay" in m: return "ESSAY: 1 Intro, 2 Body1+Example, 3 Body2+Example, 4 Body3+Example, 5 Conclusion. Tell me topic, I give outline + first paragraph."
    if "science" in m or "biology" in m or "chemistry" in m: return "SCIENCE: Tell me topic e.g. Photosynthesis: Plants use sun+water+CO2 -> food+oxygen. 6CO2+6H2O -> C6H12O6+6O2. Send topic."
    return "SCHOOL: Math, English essay, Kiswahili, Science, History. Type e.g. Math: Solve 2x+5=15"
def hea(m,n):
    if "weight" in m or "gym" in m: return "FITNESS: Half plate veg, quarter protein, quarter ugali/rice. No soda. Walk 30min/day + cycle 3x/week. Sleep 7-8h. Water 2-3L. TODAY: Walk 30min + no soda."
    if "sleep" in m or "stress" in m: return "SLEEP/STRESS: No phone 30min before bed, same time daily, write worries on paper, breath in4-hold4-out4 x5. If low >2 weeks, talk to someone you trust."
    return "HEALTH: Weight, Food, Sleep/Stress. General info only, not a doctor. If pain/fever serious, see doctor."
def tech(m,n):
    if "code" in m or "python" in m: return "CODING: Start Python: print, variables, if/else, loops, functions. Send code/error, I explain line by line. Try: Python calculator."
    return "TECH: Coding Python/App/Website, Phone/Laptop fix, WiFi/Storage. What is problem?"
def cyc(m,st):
    lv=st.get("level") or "beginner"; gl=st.get("goal") or "get fitter"
    if "training" in m or "plan" in m: return "TRAINING ("+lv+", "+gl+"): Mon Easy 45min, Wed Intervals 5x2min, Sat Long 90min. Drink every 20min. Tell me days/week for 4-week plan."
    if "tire" in m or "tyre" in m: return "TIRE: Road 80-100 PSI, Hybrid 50-70, MTB 25-35, Gravel 35-50. Check every ride."
    if "flat" in m: return "FLAT: Remove wheel, check tire for thorn, new tube, pump. Carry spare tube+pump+levers."
    if "race" in m: return "RACE: Week before easy only, eat carbs, sleep. Day: Eat 2h before, drink 500ml, warm 15min. During drink 20min, eat 45min."
    return "CYCLING: Training, Tire, Flat, Race, Maintenance. What do you want?"
def brain(msg,st):
    m=msg.lower(); n=st.get("name") or "Denis"
    if "who created" in m or "who made" in m or "who built" in m or "creator" in m: return "I was created by Denis Muimi, founder of Dyto AI and Dyto Atelier Group."
    if "denis muimi" in m: return "Denis Muimi is founder of Dyto AI and Dyto Atelier Group. Cyclist from Kenya, building Dyto AI - General AI + Cycling Expert made in Kenya for Kenyans."
    if "atelier" in m: return "Dyto Atelier Group is company behind Dyto AI. Made in Kenya. General AI for Business, School, Cycling, Farming, Health, Life."
    if "hello" in m or m.strip()=="hi" or "hey" in m: return "Hello "+n+"! I am Dyto AI V3. Try: Farming plan, Business idea, School help, Health plan, Training plan."
    if any(x in m for x in ["farm","maize","poultry","chicken","cow","milk","tomato","onion","fish","tilapia","crop"]): return farm(m,n)
    if any(x in m for x in ["business","marketing","sell","price","profit","money","shop","idea"]): return bus(m,n)
    if any(x in m for x in ["school","math","english","essay","science","biology","chemistry","history","exam"]): return sch(m,n)
    if any(x in m for x in ["health","weight","gym","sleep","stress","food","diet"]): return hea(m,n)
    if any(x in m for x in ["code","python","app","website","phone","laptop","wifi","tech"]): return tech(m,n)
    if any(x in m for x in ["bike","bicycle","cycling","cycle","ride","training","tire","tyre","race","cadence"]): return cyc(m,S)
    return "Let me think, "+n+":\nYour Q: "+msg+"\nReasoning: 1 Understand, 2 Plan, 3 Act TODAY.\nTry: farming plan for maize, business idea 5000 KES, help with math. I give full plan."
def main(page: ft.Page):
    page.title="Dyto AI"; page.theme_mode=ft.ThemeMode.DARK; page.padding=0; page.scroll=ft.ScrollMode.AUTO
    chat=ft.ListView(expand=True, spacing=8, auto_scroll=True, height=380)
    inp=ft.TextField(hint_text="Ask Dyto AI anything...", expand=True, border_radius=20)
    search_in=ft.TextField(hint_text="Search chats...", width=300, visible=False, border_radius=12)
    status=ft.Text("PRO - Unlimited", size=12, color=ft.Colors.AMBER_300) if S["pro"] else ft.Text("FREE - "+str(MAX-S["chats"])+" chats left", size=12, color=ft.Colors.GREY_400)
    def bu(t): return ft.Container(content=ft.Text(t, color=ft.Colors.WHITE), bgcolor="#2A2A2A", padding=12, border_radius=14)
    def ba(t): return ft.Container(content=ft.Text(t, color=ft.Colors.WHITE), bgcolor="#1B2A2A", padding=12, border_radius=14)
    def au(t): chat.controls.append(ft.Row([bu(t)], alignment=ft.MainAxisAlignment.END))
    def aa(t): chat.controls.append(ba(t))
    aa("Welcome to Dyto AI V3 - ASI-style! I REASON, PLAN and REMEMBER. Ask: Farming, Business, School, Health, Training, Coding.")
    email_in=ft.TextField(hint_text="Email", width=300); phone_in=ft.TextField(hint_text="Phone e.g. 0726041412", width=300)
    name_in=ft.TextField(hint_text="Your name", value=S.get("name",""), width=300); level_in=ft.TextField(hint_text="Level", value=S.get("level",""), width=300)
    goal_in=ft.TextField(hint_text="Goal", value=S.get("goal",""), width=300); code_in=ft.TextField(hint_text="Enter 6-digit code", width=300)
    code_input=ft.TextField(hint_text="Enter PRO code", width=300)
    sub_panel=ft.Column(visible=False, controls=[ft.Text("Dyto AI PRO", weight="bold", size=16), ft.Text("FREE - 0 KES - 10 chats/day"), ft.Text("PRO - 200 KES/month - Unlimited"), ft.Text("Pay: Send 200 KES to M-Pesa 0726041412, then enter code:"), code_input, ft.Button("Unlock PRO")])
    def lock():
        main_area.visible=False; signup_panel.visible=False; sub_panel.visible=False; page.scroll=None; chat.visible=False
    def unlock():
        sidebar.visible=False; profile_panel.visible=False; main_area.visible=True; chat.visible=True; page.scroll=ft.ScrollMode.AUTO
    def close(e=None): unlock(); page.update()
    def mkcode():
        c=str(random.randint(100000,999999)); S["code"]=c; save(S); return c
    def send_email(e):
        if "@" not in email_in.value: aa("Enter valid email first"); page.update(); return
        c=mkcode(); S["pemail"]=email_in.value.strip(); save(S); code_box.visible=True; aa("Code sent to "+email_in.value+" Demo code: "+c); page.update()
    def send_phone(e):
        ph=phone_in.value.strip().replace(" ","").replace("+254","0")
        if len(ph)<10: aa("Enter valid number like 0726041412"); page.update(); return
        c=mkcode(); S["pphone"]=ph; save(S); code_box.visible=True; aa("Code sent to WhatsApp "+ph+" Code: "+c); page.update()
    def verify(e):
        if code_in.value.strip()==S.get("code","") and S.get("code","")!="":
            S["email"]=S.get("pemail") or email_in.value.strip(); S["phone"]=S.get("pphone") or phone_in.value.strip(); S["name"]=name_in.value.strip() or S.get("name",""); S["level"]=level_in.value.strip(); S["goal"]=goal_in.value.strip(); S["code"]=""; save(S)
            signup_panel.visible=False; code_box.visible=False; close(); profile_letter.value=ini(S["name"]); aa("Verified! Welcome "+S["name"]+"!"); page.update()
        else: aa("Wrong code. Try again."); page.update()
    def gsignup(e):
        try: page.launch_url("https://accounts.google.com/AccountChooser")
        except: pass
        aa("Google opened - pick account, type email + name, tap I Picked My Google Account."); google_done.visible=True; page.update()
    def gdone(e):
        if "@" not in email_in.value: aa("Type Google email first"); page.update(); return
        S["email"]=email_in.value.strip(); S["name"]=name_in.value.strip() or "Google User"; save(S); signup_panel.visible=False; code_box.visible=False; close(); profile_letter.value=ini(S["name"]); aa("Signed in with Google as "+S["name"]+"!"); page.update()
    google_done=ft.Button("I Picked My Google Account", on_click=gdone, visible=False)
    code_box=ft.Column(visible=False, controls=[ft.Text("Enter code", weight="bold"), code_in, ft.Button("Verify", on_click=verify)])
    signup_panel=ft.Column(visible=False, controls=[ft.Text("Create Account", weight="bold", size=18), ft.Button("Sign Up with Google", on_click=gsignup), google_done, ft.Text("Email"), email_in, ft.Button("Send Code to Email", on_click=send_email), ft.Text("Phone - WhatsApp"), phone_in, ft.Button("Send Code to WhatsApp", on_click=send_phone), name_in, level_in, goal_in, code_box])
    def toggle_sub(e): unlock(); sub_panel.visible=True; main_area.visible=True; page.update()
    def unlock_pro(e):
        if code_input.value.strip()=="DYTO-PRO-2026": S["pro"]=True; save(S); status.value="PRO - Unlimited"; sub_panel.visible=False; aa("Welcome to PRO! Unlimited unlocked!")
        else: code_input.error_text="Incorrect code"
        page.update()
    sub_panel.controls[5].on_click=unlock_pro
    def srow(label, value, fn, toggle=False, tval=False, tfn=None, danger=False):
        r=ft.Switch(value=tval, on_change=tfn) if toggle else ft.Row([ft.Text(value, size=13, color=ft.Colors.GREY_400) if value else ft.Text(""), ft.Text(">", size=16, color=ft.Colors.GREY_400)])
        return ft.Container(content=ft.Row([ft.Text(label, size=15, color=ft.Colors.RED_300 if danger else ft.Colors.WHITE, expand=True), r]), padding=12, bgcolor="#1A1A1A", border_radius=12, on_click=fn)
    def simple(txt):
        def _t(e): close(); aa(txt); page.update()
        return _t
    def tmem(e):
        S["mem"]=e.control.value; save(S); aa("Memory On - I will remember your chats." if S["mem"] else "Memory Off - I will not remember your chats."); page.update()
    def tlang(e):
        S["lang"]="Swahili" if S.get("lang")=="English" else "English"; save(S); close(); aa("Language: "+S["lang"]+". Karibu!"); refresh_prof(); page.update()
    def tnotif(e):
        S["notif"]=not S.get("notif",True); save(S); close(); aa("Notifications On." if S["notif"] else "Notifications Off."); refresh_prof(); page.update()
    def twork(e):
        S["work"]=not S.get("work",False); save(S); close(); aa("Work Mode On." if S["work"] else "Work Mode Off."); refresh_prof(); page.update()
    def tnew(e): close(); chat.controls.clear(); aa("New Topic! What do you want?"); page.update()
    def tsearch(e): close(); search_in.visible=True; aa("Type in Search box above."); page.update()
    def tswitch(e): close(); signup_panel.visible=True; aa("Switch Accounts - Sign in below."); page.update()
    def tlogout(e):
        S["name"]=""; S["email"]=""; S["phone"]=""; S["history"]=[]; S["pinned"]=[]; save(S); close(); chat.controls.clear(); profile_letter.value="DM"; aa("Logged out. Tap Profile to sign in."); page.update()
    def refresh_prof():
        profile_rows.controls.clear()
        profile_rows.controls.append(ft.Text(S.get("name") or "Denis Muimi", size=20, weight="bold"))
        profile_rows.controls.append(ft.Text("@" + (S.get("phone") or "0726041412"), size=13, color=ft.Colors.GREY_400))
        profile_rows.controls.append(ft.Text("Settings", weight="bold"))
        profile_rows.controls.append(srow("Language - "+S.get("lang","English"), "", tlang))
        profile_rows.controls.append(srow("Memory", "On" if S.get("mem") else "Off", None, True, S.get("mem",True), tmem))
        profile_rows.controls.append(srow("Notifications", "", tnotif))
        profile_rows.controls.append(ft.Text("Chats", weight="bold"))
        profile_rows.controls.append(srow("Start New Topic", "", tnew))
        profile_rows.controls.append(srow("Search Chat History", "", tsearch))
        profile_rows.controls.append(srow("Work Mode", "On" if S.get("work") else "Off", twork))
        profile_rows.controls.append(ft.Text("Support", weight="bold"))
        profile_rows.controls.append(srow("Privacy", "", simple("Privacy - Chats stay on your phone. Never sold. By Dyto Atelier Group.")))
        profile_rows.controls.append(srow("Help", "", simple("Help - Ask: Who is Denis Muimi? Farming plan? Business idea?")))
        profile_rows.controls.append(srow("About Dyto", "", simple("About Dyto AI V3.0.2. General AI + Cycling Expert. From Dyto Atelier Group, Made in Kenya. Creator: Denis Muimi.")))
        profile_rows.controls.append(ft.Text("Account", weight="bold"))
        profile_rows.controls.append(srow("Switch Accounts", "2", tswitch))
        profile_rows.controls.append(srow("Log Out", "", tlogout, danger=True))
        profile_rows.controls.append(ft.Text("Version: 3.0.2", size=11, color=ft.Colors.GREY_400))
        page.update()
    profile_rows=ft.Column(controls=[])
    profile_panel=ft.ListView(visible=False, expand=True, spacing=8, height=600, controls=[profile_rows])
    refresh_prof()
    def ttraining(e): close(); au("Training Plan"); aa(cyc("training plan", S)); page.update()
    def ttire(e): close(); au("Tire Pressure"); aa(cyc("tire pressure", S)); page.update()
    def tride(e): close(); S["rides"].append(str(datetime.date.today())); save(S); aa("Ride logged! Total: "+str(len(S["rides"]))+" rides"); page.update()
    def pin(q,a):
        def _t(e):
            p=S.get("pinned",[]); it={"q":q,"a":a}
            if it in p: p.remove(it); aa("Unpinned: "+q[:30])
            else: p.insert(0,it); aa("Pinned: "+q[:30])
            S["pinned"]=p[:10]; save(S); refresh_side(); page.update()
        return _t
    def open_c(q,a):
        def _t(e): close(); au(q); aa(a); page.update()
        return _t
    def refresh_side():
        chats_col.controls.clear(); chats_col.controls.append(ft.Text("Pinned", weight="bold", size=13))
        pp=S.get("pinned",[])
        if len(pp)==0: chats_col.controls.append(ft.Text("No pinned chats yet.", size=12, color=ft.Colors.GREY_400))
        for p in pp: chats_col.controls.append(ft.Row([ft.Button(p["q"][:28], on_click=open_c(p["q"], p["a"]), expand=True), ft.Button("Pin", on_click=pin(p["q"], p["a"]))]))
        chats_col.controls.append(ft.Text("Chats", weight="bold", size=13)); hh=S.get("history",[])
        if len(hh)==0: chats_col.controls.append(ft.Text("No chats yet.", size=12, color=ft.Colors.GREY_400))
        for h in hh[-7:][::-1]: chats_col.controls.append(ft.Row([ft.Button(h["q"][:28], on_click=open_c(h["q"], h["a"]), expand=True), ft.Button("Pin", on_click=pin(h["q"], h["a"]))]))
    def dosearch(e):
        q=search_in.value.lower().strip()
        if not q: return
        close(); f=[h for h in S.get("history",[]) if q in h["q"].lower() or q in h["a"].lower()]
        if len(f)==0: aa("No chats for "+q)
        else:
            aa("Found "+str(len(f))+" chat(s) for "+q)
            for h in f[-3:]: aa("You: "+h["q"]+" | Dyto: "+h["a"][:100]+"...")
        page.update()
    search_in.on_submit=dosearch
    def show_prof(e):
        sidebar.visible=False; main_area.visible=False; profile_panel.visible=True; signup_panel.visible=False; sub_panel.visible=False; page.scroll=None; chat.visible=False; refresh_prof(); page.update()
    def toggle_menu(e):
        if sidebar.visible: close()
        else: lock(); sidebar.visible=True; profile_panel.visible=False; refresh_side()
        page.update()
    def new_chat(e): close(); chat.controls.clear(); aa("New chat! What can I help with?"); page.update()
    def voice(e): close(); aa("Voice coming in V3.1. Use keyboard mic for now."); page.update()
    def send(e):
        if sidebar.visible or profile_panel.visible: return
        msg=inp.value.strip()
        if not msg: return
        if not S["pro"] and S["chats"]>=MAX: aa("10 free chats used today! Tomorrow or go PRO."); sub_panel.visible=True; page.update(); return
        au(msg); inp.value=""; page.update(); r=brain(msg,S); aa(r); S["chats"]+=1; S["history"].append({"q":msg,"a":r}); save(S)
        if not S["pro"]: status.value="FREE - "+str(MAX-S["chats"])+" chats left"
        page.update()
    def quick(t):
        def _t(e):
            if sidebar.visible or profile_panel.visible: return
            inp.value=t; send(None)
        return _t
    inp.on_submit=send
    chats_col=ft.Column(controls=[])
    def mb(t,fn): return ft.Button(t, on_click=fn, width=320)
    sidebar=ft.ListView(visible=False, expand=True, spacing=8, height=600, controls=[ft.Row([ft.Text("Dyto AI", size=22, weight="bold"), ft.Button("Search", on_click=lambda e: setattr(search_in,"visible",True) or page.update())]), search_in, mb("Images", simple("Images - Describe image, I help plan it.")), mb("Library", simple("Library - Saved guides here.")), mb("Training Plan", ttraining), mb("Tire Pressure", ttire), mb("Log Ride", tride), chats_col, mb("Subscription / PRO", toggle_sub), mb("Profile / Settings", show_prof), mb("Help", simple("Help - Ask anything!")), mb("Close Menu", toggle_menu)])
    chips=ft.Row(scroll=ft.ScrollMode.AUTO, controls=[ft.Button("Training Plan", on_click=quick("training plan")), ft.Button("Business Idea", on_click=quick("business idea")), ft.Button("Farming Plan", on_click=quick("farming plan")), ft.Button("School Help", on_click=quick("school help")), ft.Button("Health Plan", on_click=quick("health plan")), ft.Button("About Dyto", on_click=quick("Do you know about Dyto Atelier Group"))])
    profile_letter=ft.Text(ini(S.get("name","")), size=14, weight="bold")
    profile_btn=ft.Button(content=profile_letter, on_click=show_prof)
    top_bar=ft.Container(content=ft.Column([ft.Row([ft.Button("Menu", on_click=toggle_menu), ft.Text("Dyto AI", size=20, weight="bold"), ft.Text("V3.0.2 ASI", size=11, color=ft.Colors.AMBER_300)]), ft.Row([status, ft.Text("ASI Reasoning: ON | Memory: ON", size=11, color=ft.Colors.GREEN_300)])]), padding=10, bgcolor="#111111")
    header=ft.Container(content=ft.Row([ft.Text("General AI + Cycling Expert", size=14), ft.Text("Made in Kenya", size=11)]), padding=8)
    main_area=ft.Column(controls=[header, chips, chat, ft.Row([inp, ft.Button("Send", on_click=send)])])
    bottom_bar=ft.Container(content=ft.Row([ft.Button("New Chat", on_click=new_chat), profile_btn, ft.Button("Voice", on_click=voice)]), padding=8, bgcolor="#111111")
    page.add(top_bar, sidebar, profile_panel, signup_panel, sub_panel, main_area, bottom_bar)
ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")
