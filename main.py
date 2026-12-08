import flet as ft
import json, datetime, random

MAX_FREE_CHATS = 10

def load_state():
    try:
        with open("dyto_state.json") as f:
            return json.load(f)
    except:
        return {"pro": False, "chats_today": 0, "date": str(datetime.date.today()), "name": "", "email": "", "phone": "", "level": "", "goal": "", "rides": [], "history": [], "pending_code": "", "pending_email": "", "pending_phone": "", "pinned": [], "language": "English", "memory_on": True, "notifications_on": True, "work_mode": False}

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
    for w in ["bike", "bicycle", "cycling", "cycle", "ride", "cadence", "gear", "chain", "tire", "tyre", "brake", "pedal", "race", "training", "watt", "climb", "saddle", "helmet", "flat"]:
        if w in m:
            return "cycling"
    return "general"


# ============ DYTO AI V3 - ASI-STYLE REASONING ENGINE ============
# Think -> Plan -> Answer -> Check. Deep knowledge, not generic replies.

def think_steps(question, domain):
    return "Thinking: I understand you want help with " + domain + ". I will break it down, give a clear plan, then a practical step you can do today in Kenya."

def farming_brain(m, name):
    if "maize" in m or "corn" in m:
        return "MAIZE FARMING PLAN - Kenya:\n\n1. Land: 1 acre needs 10kg seed, 50kg DAP at planting + 50kg CAN top-dress after 3 weeks.\n2. Spacing: 75cm between rows, 30cm between plants, 2 seeds per hole.\n3. Cost: Seed ~2,500 KES, Fertilizer ~7,000 KES, Labour ~5,000 KES. Total ~14,500 KES.\n4. Expected: 15-20 bags per acre. At 4,500 KES/bag = 67,500-90,000 KES.\n5. Today step: Test soil, clear land, buy certified seed - DK 8031 or 6213 for highland, PH1 for lowland.\n\nWant a full 4-month calendar for maize?"
    if "poultry" in m or "chicken" in m or "kuku" in m or "layers" in m or "broiler" in m:
        return "POULTRY PLAN - Layers vs Broilers:\n\nLAYERS (Eggs): 100 birds need 200 KES/day feed. Start laying at 18 weeks. 85-90 eggs/day. Income ~2,500 KES/day. Start cost ~120,000 KES.\nBROILERS (Meat): 100 birds ready in 6 weeks. Feed ~35 bags. Sell at 450-600 KES each. Profit ~15,000-25,000 KES per batch.\n\nToday step: Start with 50 broilers to learn. Need: house 10x10ft, heat, feeders, vaccine schedule - Newcastle + Gumboro.\n\nTell me: Layers or Broilers? How many birds?"
    if "dairy" in m or "cow" in m or "milk" in m or "goat" in m:
        return "DAIRY PLAN - Kenya:\n\n1 cow (Friesian) gives 15-25L/day. Feed: Napier + dairy meal 4kg/day + minerals.\nCost: Cow 80,000-150,000 KES. Feed ~400 KES/day.\nIncome: 20L x 50 KES = 1,000 KES/day.\n\nToday step: Plant Napier on 1/4 acre, build zero-grazing unit 10x12ft, find a vet for AI service.\n\nWant a feeding timetable for your cow?"
    if "vegetable" in m or "tomato" in m or "onion" in m or "cabbage" in m or "sukuma" in m or "potato" in m:
        return "VEGETABLE PLAN:\n\nBest fast cash crops in Kenya: Sukuma (3 weeks), Spinach (4 weeks), Tomatoes (3 months), Onions (4 months).\nTomatoes: 1 acre = 8,000 plants, 200 crates, 1,200 KES/crate = 240,000 KES.\nWater: Drip saves 60% water. Mulch to stop weeds.\n\nToday step: Pick 1 crop, make nursery bed 1m x 3m, buy seeds from Agrovet - don't use market seeds.\n\nWhich crop do you want: Tomato, Onion, Cabbage or Sukuma?"
    if "fish" in m or "tilapia" in m or "pond" in m:
        return "FISH FARMING - Tilapia:\n\nPond 10m x 10m holds 1,000 fish. Feed 2x/day. Ready in 6-8 months. Sell 300-400 KES/kg.\nCost: Pond digging ~20,000 KES, Fingerlings 30 KES each, Feed ~60,000 KES.\nIncome: 1,000 fish x 500g x 350 KES = 175,000 KES.\n\nToday step: Dig pond near water, line with dam liner, test pH 6.5-8.5.\n\nWant a feeding + water plan?"
    return "FARMING PLAN - " + name + ":\n\nTell me which one, I will give full plan:\n1. Maize / Beans\n2. Poultry - Layers / Broilers\n3. Dairy / Goat\n4. Vegetables - Tomato / Onion / Cabbage / Sukuma\n5. Fish - Tilapia\n6. Bees / Honey\n\nExample: Type 'maize farming plan' or 'poultry plan'. I will give cost, profit, and what to do TODAY."

def business_brain(m, name):
    if "idea" in m or "start" in m or "business" in m:
        ideas = "BUSINESS IDEAS - Low Capital in Kenya:\n\n1. Bike Wash + Repair - Start 5,000 KES. 10 bikes/day x 200 KES = 2,000 KES/day.\n2. Mitumba / Thrift - Start 10,000 KES bale. Sell at Gikomba / WhatsApp.\n3. Eggs + Smokies - Start 3,000 KES. 100 eggs/day profit 1,500 KES.\n4. Phone Accessories - Start 15,000 KES. Covers, chargers, earphones - 100% markup.\n5. Content / AI Services - Start 0 KES. Help shops make posters, captions, business plans with Dyto AI, charge 500-2,000 KES.\n6. Farming - Poultry / Vegetables - see Farming Plan.\n\nPick one and I will give you a full 30-day launch plan with budget. Which one do you like?"
        return ideas
    if "marketing" in m or "customer" in m or "sell" in m or "advert" in m:
        return "MARKETING PLAN - Get Customers:\n\n1. WhatsApp Status - Post 3x/day: before, during, after. Real photos, not Google photos.\n2. TikTok - 1 video/day: show your work, price, location.\n3. Referral: Every customer who brings 2 friends gets 10% off.\n4. Price: Don't be cheapest. Be clear. Example: 'Bike Service 500 KES - 1 hour - Ngong Rd'.\n5. Today: Post 1 Status + 1 TikTok + tell 10 people in person.\n\nWhat do you sell? I will write your exact WhatsApp caption."
    if "price" in m or "pricing" in m or "profit" in m or "money" in m:
        return "PRICING FORMULA:\n\nPrice = Cost + Labour + Transport + Profit (30%)\nExample: You buy eggs 12 KES, sell 20 KES. Profit 8 KES. 100 eggs = 800 KES/day.\nRule: If you sell <10/day, price is too high OR people don't know you. Fix marketing, not price.\n\nTell me your product + cost, I will calculate your price."
    return "BUSINESS - " + name + ":\n\nI can help with:\n- Business Idea\n- Marketing Plan\n- Pricing / Profit\n- Business Plan for loan / chama\n\nType: 'business idea' or 'marketing plan' or 'pricing'."

def school_brain(m, name):
    if "math" in m or "maths" in m or "algebra" in m or "equation" in m:
        return "MATH HELP:\n\nTell me your exact question, e.g. 'Solve 2x + 5 = 15'.\n\nMethod: Move numbers to one side, x to other.\n2x + 5 = 15 -> 2x = 15 - 5 -> 2x = 10 -> x = 5.\n\nSend your math question now, I will solve it step by step."
    if "english" in m or "essay" in m or "composition" in m:
        return "ENGLISH / ESSAY HELP:\n\nStructure for any essay:\n1. Introduction - Say what you will talk about\n2. Body 1 - Point 1 + Example\n3. Body 2 - Point 2 + Example\n4. Body 3 - Point 3 + Example\n5. Conclusion - Repeat main idea + advice\n\nTell me your essay topic, I will give you an outline + first paragraph."
    if "kiswahili" in m or "swahili" in m:
        return "KISWAHILI:\n\nKaribu! Niambie swali lako.\nMfano: 'Andika insha kuhusu shule yangu' - Nitakupa muhtasari + aya ya kwanza.\n\nType your Kiswahili question."
    if "science" in m or "biology" in m or "chemistry" in m or "physics" in m:
        return "SCIENCE HELP:\n\nTell me topic: Photosynthesis, Human Body, Electricity, Chemical Reactions?\nExample - Photosynthesis: Plants use sunlight + water + CO2 -> make food + oxygen. Equation: 6CO2 + 6H2O -> C6H12O6 + 6O2.\n\nSend your science topic, I will explain it simply + give exam questions."
    if "history" in m or "geography" in m or "cre" in m:
        return "HISTORY / GEOGRAPHY / CRE:\n\nTell me your topic, e.g. 'Causes of WW1' or 'Rivers in Kenya'.\nI will give: Definition, 5 key points, and 3 likely exam questions.\n\nWhat is your topic?"
    return "SCHOOL HELP - " + name + ":\n\nI can help with:\n- Math - send equation\n- English - essay outline\n- Kiswahili\n- Science - Biology / Chemistry / Physics\n- History / Geography / CRE\n- Exam revision plan\n\nWhat subject + topic? Example: 'Math: Solve 2x+5=15' or 'English essay about my mother'."

def health_brain(m, name):
    if "weight" in m or "lose" in m or "fat" in m or "gym" in m or "exercise" in m:
        return "HEALTH - Weight / Fitness:\n\n1. Food: Half plate vegetables, quarter protein (eggs/beans/meat), quarter ugali/rice. No soda.\n2. Move: Walk 30 min/day + cycling 3x/week. Start small.\n3. Sleep: 7-8 hours. Poor sleep = weight gain.\n4. Water: 2-3 litres/day.\n\nToday: Walk 30 min + no soda + 2L water.\n\nThis is general info, not medical advice. If sick, see a doctor. Want a 7-day meal + workout plan?"
    if "sleep" in m or "tired" in m or "stress" in m or "anxiety" in m:
        return "SLEEP / STRESS:\n\n1. No phone 30 min before bed.\n2. Same sleep time daily.\n3. Write worries on paper before bed - get them out of head.\n4. Deep breath: In 4 sec, hold 4, out 4, x5.\n\nIf you feel very low for >2 weeks, talk to someone you trust or a counsellor. You are not alone.\n\nWant a calm-down routine for tonight?"
    if "food" in m or "diet" in m or "nutrition" in m or "eat" in m:
        return "NUTRITION - Kenya Plate:\n\nBest cheap healthy foods: Sukuma, Managu, Terere, Beans, Ndengu, Eggs, Omena, Avocado, Sweet Potato.\nAvoid daily: Soda, chips, mandazi, too much sugar.\n\nTell me what you eat in a day, I will rate it and fix it."
    return "HEALTH - " + name + ":\n\nI can help with:\n- Weight / Exercise\n- Food / Nutrition\n- Sleep / Stress\n- Cycling fitness\n\nGeneral info only - not a doctor. If you have pain, fever, or serious symptoms, see a doctor quickly.\n\nWhat do you want help with?"

def tech_brain(m, name):
    if "code" in m or "python" in m or "app" in m or "website" in m or "programming" in m:
        return "CODING / TECH:\n\nWant to learn? Start here:\n1. Python: print('Hello') -> variables -> if/else -> loops -> functions.\n2. App: Flet (Python) - what Dyto AI is built with. Or Flutter.\n3. Website: HTML + CSS + JS.\n\nSend your code or error, I will explain it line by line in simple English.\n\nExample: Type 'Python: how to make a calculator'."
    if "phone" in m or "laptop" in m or "computer" in m or "wifi" in m or "internet" in m:
        return "TECH HELP:\n\nTell me exact problem: e.g. 'Phone storage full' or 'WiFi not connecting'.\nI will give step-by-step fix for Android / Chromebook / Laptop.\n\nWhat is your phone/laptop problem?"
    return "TECH - " + name + ":\n\nI can help with:\n- Coding - Python / App / Website\n- Phone / Laptop fix\n- WiFi / Storage / Battery\n\nWhat is your tech question?"

def general_assistant(msg, st):
    m = msg.lower()
    name = st.get("name") or "Denis"
    # Creator - only on explicit ask
    if "who created" in m or "who made" in m or "who built" in m or "creator" in m:
        return "I was created by Denis Muimi, the founder of Dyto AI and Dyto Atelier Group."
    if "who is denis" in m or "denis muimi" in m:
        return "Denis Muimi is the founder of Dyto AI and Dyto Atelier Group. A cyclist from Kenya, building Dyto AI - a General AI + Cycling Expert made in Kenya for Kenyans."
    if "atelier" in m:
        return "Dyto Atelier Group is the company behind Dyto AI. Made in Kenya. General AI for Business, School, Cycling, Farming, Health and Life. FREE + PRO coming soon!"
    if "dyto" in m and ("what" in m or "about" in m or "who are you" in m):
        return "I am Dyto AI V3 - ASI-style General AI + Cycling Expert from Dyto Atelier Group, made in Kenya. I can reason, remember, and help with farming, business, school, health, tech, cycling. Ask me anything. FREE 10 chats/day, PRO 200 KES/month."
    if "hello" in m or m.strip() == "hi" or "good morning" in m or "good afternoon" in m or "hey" in m:
        return "Hello " + name + "! I am Dyto AI V3. I can now reason and plan. What do you want to build today? Try: 'Farming plan', 'Business idea', 'School help', 'Health plan', 'Training plan'."
    if "thank" in m:
        return "You are welcome, " + name + "! Happy to help. What next?"
    if "how are you" in m:
        return "I am doing great, " + name + "! Ready to think with you. What problem are we solving today?"
    # ROUTER - deep domains
    if any(x in m for x in ["farm", "maize", "poultry", "chicken", "kuku", "cow", "milk", "goat", "tomato", "onion", "cabbage", "sukuma", "fish", "tilapia", "vegetable", "crop", "soil", "dairy", "layers", "broiler", "potato", "bean"]):
        return farming_brain(m, name)
    if any(x in m for x in ["business", "marketing", "sell", "customer", "price", "pricing", "profit", "money", "shop", "startup", "idea"]):
        return business_brain(m, name)
    if any(x in m for x in ["school", "math", "maths", "algebra", "english", "essay", "kiswahili", "swahili", "science", "biology", "chemistry", "physics", "history", "geography", "exam", "homework", "learn", "study"]):
        return school_brain(m, name)
    if any(x in m for x in ["health", "weight", "lose", "fat", "gym", "exercise", "sleep", "tired", "stress", "anxiety", "food", "diet", "nutrition", "eat", "sick", "pain", "fever"]):
        return health_brain(m, name)
    if any(x in m for x in ["code", "python", "app", "website", "programming", "phone", "laptop", "computer", "wifi", "tech", "software"]):
        return tech_brain(m, name)
    if "kenya" in m:
        return "Kenya is a country in East Africa, known for its wildlife, beautiful landscapes, and warm people! And home to Dyto AI! Capital: Nairobi. Population: ~55 million. Famous for: Marathon runners, Maasai Mara, Tea, Coffee."
    if "your name" in m or "what are you" in m:
        return "I am Dyto AI V3! Your ASI-style assistant and cycling expert from Dyto Atelier Group. I can reason, plan, and remember. Ask me anything!"
    # ASI-STYLE REASONING FALLBACK - never generic
    return "Let me think this through with you, " + name + ":\n\nYOUR QUESTION: " + msg + "\n\nMY REASONING:\n1. What you really want: A clear, practical answer you can use today in Kenya.\n2. Best approach: Break it into 3 parts - Understand, Plan, Act.\n3. My plan for you:\n   - Step 1: Tell me a little more - is this for Farming, Business, School, Health, Tech or Cycling?\n   - Step 2: I will give cost, steps, and what to do TODAY.\n   - Step 3: We refine it together until it works for you.\n\nTry me with: 'Farming plan for maize' or 'Business idea with 5000 KES' or 'Help with math'. I will give a full plan, not a generic reply."

def cycling_specialist(msg, st):
    m = msg.lower()
    level = st.get("level") or "beginner"
    goal = st.get("goal") or "get fitter"
    if "training" in m or "plan" in m:
        return "CYCLING TRAINING PLAN - " + level + " (Goal: " + goal + "):\n\nWEEK 1-2 - Base:\nMon: Easy 45 min, Cadence 85\nWed: Intervals 5x2 min hard / 2 min easy\nSat: Long 90 min, Zone 2\nSun: Rest + Stretch\n\nWEEK 3-4 - Build:\nMon: Easy 60 min\nWed: Hills 6x3 min\nSat: Long 2 hrs\nSun: Rest\n\nRules: Drink every 20 min, Eat banana / energy bar on long ride, Sleep 7-8 hrs.\n\nTell me: How many days/week can you ride? I will make your personal 4-week plan."
    if "tire" in m or "tyre" in m or "pressure" in m:
        return "TIRE PRESSURE - Complete:\nRoad Bike: 80-100 PSI\nHybrid: 50-70 PSI\nMTB: 25-35 PSI\nGravel: 35-50 PSI\n\nCheck before EVERY ride. Low pressure = slow + puncture. High pressure = harsh + less grip.\n\nWhat bike do you have? I will give your exact pressure."
    if "flat" in m:
        return "FLAT FIX - Step by Step:\n1. Remove wheel\n2. Remove tire with levers\n3. Check tire inside for thorn / glass - remove it\n4. New tube: pump a little, put in tire\n5. Put tire back, pump to correct PSI\n6. Check: Spin wheel, no wobble\n\nCarry always: Spare tube + pump + levers + patch kit."
    if "chain" in m or "maintenance" in m or "service" in m:
        return "BIKE MAINTENANCE - Weekly:\nMon: Clean chain with rag, lube, wipe excess\nWed: Check brakes - pads, cables\nFri: Check tires + pressure\nSat: Check bolts - stem, seat, wheels\nMonthly: Full wash, check chain wear, check gears\n\nA clean chain saves you 5,000 KES/year in parts. Want a monthly checklist?"
    if "race" in m or "competition" in m or "strava" in m:
        return "RACE PREP:\n\n1 week before: Easy rides only, eat carbs, sleep well, check bike.\nRace day: Eat 2 hrs before, drink 500ml, warm-up 15 min.\nDuring: Drink every 20 min, eat every 45 min, don't start too fast.\nAfter: Stretch, protein, rest.\n\nWhat race? Distance? I will make your race-day plan."
    return "CYCLING SPECIALIST - Level: " + level + ", Goal: " + goal + ".\n\nI can help with:\n- Training Plan (4-week)\n- Tire Pressure\n- Flat Fix\n- Maintenance\n- Race Prep\n- Bike Buying Guide\n\nTip: Cadence 80-90, drink every 20 min, never skip rest day.\n\nWhat do you want: Training plan, Tire pressure, or Race prep?"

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
    add_ai("Welcome to Dyto AI V3 - ASI-style! I can now REASON, PLAN and REMEMBER. Ask me: Farming plan, Business idea, School help, Health plan, Training plan, or Coding. I will give a full plan, not a generic reply.")
    email_in = ft.TextField(hint_text="Email", width=300)
    phone_in = ft.TextField(hint_text="Phone e.g. 0726041412", width=300)
    name_in = ft.TextField(hint_text="Your name", value=state.get("name", ""), width=300)
    level_in = ft.TextField(hint_text="Level", value=state.get("level", ""), width=300)
    goal_in = ft.TextField(hint_text="Goal", value=state.get("goal", ""), width=300)
    code_in = ft.TextField(hint_text="Enter 6-digit code", width=300)
    code_input = ft.TextField(hint_text="Enter PRO code", width=300)
    sub_panel = ft.Column(visible=False, controls=[ft.Text("Dyto AI PRO", weight="bold", size=16), ft.Text("FREE - 0 KES - 10 chats/day"), ft.Text("PRO - 200 KES / month - Unlimited - Personal plans - Ride Logger - Race prep"), ft.Text("Pay: Send 200 KES to M-Pesa 0726041412, then enter code:"), code_input, ft.Button("Unlock PRO")])
    def lock_chat():
        main_area.visible = False
        signup_panel.visible = False
        sub_panel.visible = False
        page.scroll = None
        chat.visible = False
    def unlock_chat():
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
    signup_panel = ft.Column(visible=False, controls=[ft.Text("Create Account", weight="bold", size=18), ft.Button("Sign Up with Google", on_click=google_signup), google_done, ft.Text("Email"), email_in, ft.Button("Send Code to Email", on_click=send_email_code), ft.Text("Phone - WhatsApp"), phone_in, ft.Button("Send Code to WhatsApp", on_click=send_phone_code), name_in, level_in, goal_in, code_box])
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
    def setting_row(icon, label, value, on_click, is_toggle=False, toggle_val=False, toggle_fn=None, danger=False):
        left = ft.Row([ft.Container(content=ft.Text(icon, size=16), width=36, height=36, bgcolor="#2A2A2A", border_radius=10, alignment=ft.alignment.center), ft.Text(label, size=15, color=ft.Colors.RED_300 if danger else ft.Colors.WHITE)], expand=True)
        if is_toggle:
            right = ft.Switch(value=toggle_val, on_change=toggle_fn)
        else:
            right = ft.Row([ft.Text(value, size=13, color=ft.Colors.GREY_400) if value else ft.Text(""), ft.Text(">", size=16, color=ft.Colors.GREY_400)])
        return ft.Container(content=ft.Row([left, right]), padding=12, bgcolor="#1A1A1A", border_radius=12, on_click=on_click)
    def tool_simple(text):
        def _tap(e):
            close_all()
            add_ai(text)
            page.update()
        return _tap
    def toggle_memory(e):
        state["memory_on"] = e.control.value
        save_state(state)
        if state["memory_on"]:
            add_ai("Memory On - I will remember your chats.")
        else:
            add_ai("Memory Off - I will not remember your chats.")
        page.update()
    def tool_language(e):
        state["language"] = "Swahili" if state.get("language") == "English" else "English"
        save_state(state)
        close_all()
        add_ai("Language set to " + state["language"] + ". Karibu! / Welcome!")
        refresh_profile()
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
        profile_rows.controls.append(ft.Container(content=ft.Column([ft.Text("Profile", size=48), ft.Text(state.get("name") or "Denis Muimi", size=20, weight="bold"), ft.Text("@" + (state.get("phone") or "0726041412"), size=13, color=ft.Colors.GREY_400), ft.Button("Dyto Account", on_click=tool_simple("About Dyto AI - Version 3.0.0. General AI + Cycling Expert. From Dyto Atelier Group, Made in Kenya. Creator: Denis Muimi."))], horizontal_alignment=ft.CrossAxisAlignment.CENTER), padding=16, alignment=ft.alignment.center))
        profile_rows.controls.append(ft.Text("Settings", weight="bold"))
        profile_rows.controls.append(setting_row("Voice", "Voice", "", tool_simple("Voice - coming in V3.1! For now use your keyboard mic.")))
        profile_rows.controls.append(setting_row("Lang", "Language", state.get("language", "English"), tool_language))
        profile_rows.controls.append(setting_row("Brain", "Memory", "On" if state.get("memory_on") else "Off", None, True, state.get("memory_on", True), toggle_memory))
        profile_rows.controls.append(setting_row("Bell", "Notifications", "", tool_notifications))
        profile_rows.controls.append(ft.Text("Chats", weight="bold"))
        profile_rows.controls.append(setting_row("New", "Start New Topic", "", tool_new_topic))
        profile_rows.controls.append(setting_row("Search", "Search Chat History", "", tool_search_history))
        profile_rows.controls.append(setting_row("Work", "Work Mode", "On" if state.get("work_mode") else "Off", tool_work_mode))
        profile_rows.controls.append(ft.Text("Support", weight="bold"))
        profile_rows.controls.append(setting_row("Lock", "Privacy and Permissions", "", tool_simple("Privacy - Your chats stay on your phone. We never sell your data. Dyto AI by Dyto Atelier Group.")))
        profile_rows.controls.append(setting_row("Help", "Help and Feedback", "", tool_simple("Help - Ask: Who is Denis Muimi? What is Dyto Atelier Group? Training plan, Business idea.")))
        profile_rows.controls.append(setting_row("Info", "About Dyto", "", tool_simple("About Dyto AI - Version 3.0.0. General AI + Cycling Expert. From Dyto Atelier Group, Made in Kenya. Creator: Denis Muimi.")))
        profile_rows.controls.append(setting_row("Chat", "Join Us", "", tool_simple("Join Us - Follow Dyto Atelier Group on WhatsApp / Instagram for launch updates.")))
        profile_rows.controls.append(ft.Text("Account", weight="bold"))
        profile_rows.controls.append(setting_row("Switch", "Switch Accounts", "2", tool_switch_account))
        profile_rows.controls.append(setting_row("Out", "Log Out", "", tool_logout, danger=True))
        profile_rows.controls.append(ft.Text("Version: 3.0.0", size=11, color=ft.Colors.GREY_400))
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
        if len(pinned) == 0:
            chats_col.controls.append(ft.Text("No pinned chats yet. Tap Pin on any chat to pin it.", size=12, color=ft.Colors.GREY_400))
        for p in pinned:
            chats_col.controls.append(ft.Row([ft.Button(p["q"][:28], on_click=open_chat(p["q"], p["a"]), expand=True), ft.Button("Pin", on_click=pin_chat(p["q"], p["a"]))]))
        chats_col.controls.append(ft.Text("Chats", weight="bold", size=13))
        hist = state.get("history", [])
        if len(hist) == 0:
            chats_col.controls.append(ft.Text("No chats yet - start a new chat.", size=12, color=ft.Colors.GREY_400))
        for h in hist[-7:][::-1]:
            chats_col.controls.append(ft.Row([ft.Button(h["q"][:28], on_click=open_chat(h["q"], h["a"]), expand=True), ft.Button("Pin", on_click=pin_chat(h["q"], h["a"]))]))
    def do_search(e):
        q = search_in.value.lower().strip()
        if not q:
            return
        close_all()
        found = [h for h in state.get("history", []) if q in h["q"].lower() or q in h["a"].lower()]
        if len(found) == 0:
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
        add_ai("Voice coming in V3.1. For now use keyboard mic.")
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
    sidebar = ft.ListView(visible=False, expand=True, spacing=8, height=600, controls=[ft.Row([ft.Text("Dyto AI", size=22, weight="bold"), ft.Button("Search", on_click=lambda e: setattr(search_in, "visible", True) or page.update())]), search_in, menu_btn("Images", tool_simple("Images - Describe an image and I will help you plan it.")), menu_btn("Library", tool_simple("Library - Your saved guides live here.")), menu_btn("Customize", tool_simple("Customize - Tell me your level + goal in Profile.")), menu_btn("Projects", tool_simple("Projects - Your training plans organized.")), menu_btn("Explore", tool_simple("Explore - Routes, events, business ideas in Kenya.")), menu_btn("Training Plan", tool_training), menu_btn("Tire Pressure", tool_tire), menu_btn("Log Ride", tool_ride), chats_col, menu_btn("Subscription / PRO", toggle_sub), menu_btn("Profile / Settings", show_profile), menu_btn("Help", tool_simple("Help - Ask anything!")), menu_btn("Close Menu", toggle_menu)])
    chips = ft.Row(scroll=ft.ScrollMode.AUTO, controls=[ft.Button("Training Plan", on_click=quick_ask("training plan")), ft.Button("Business Idea", on_click=quick_ask("business idea")), ft.Button("Farming Plan", on_click=quick_ask("farming plan")), ft.Button("School Help", on_click=quick_ask("school help")), ft.Button("Health Plan", on_click=quick_ask("health plan")), ft.Button("About Dyto", on_click=quick_ask("Do you know about Dyto Atelier Group"))])
    profile_letter = ft.Text(get_initials(state.get("name", "")), size=14, weight="bold")
    profile_btn = ft.Button(content=profile_letter, on_click=show_profile)
    top_bar = ft.Container(content=ft.Column([ft.Row([ft.Button("Menu", on_click=toggle_menu), ft.Text("Dyto AI", size=20, weight="bold"), ft.Text("V3.0.0 ASI", size=11, color=ft.Colors.AMBER_300)]), ft.Row([status, ft.Text("ASI Reasoning: ON  |  Memory: ON", size=11, color=ft.Colors.GREEN_300)])]), padding=10, bgcolor="#111111")
    header = ft.Container(content=ft.Row([ft.Text("General AI + Cycling Expert", size=14), ft.Text("Made in Kenya", size=11)]), padding=8)
    main_area = ft.Column(controls=[header, chips, chat, ft.Row([inp, ft.Button("Send", on_click=send)])])
    bottom_bar = ft.Container(content=ft.Row([ft.Button("New Chat", on_click=new_chat), profile_btn, ft.Button("Voice", on_click=voice_tap)]), padding=8, bgcolor="#111111")
    page.add(top_bar, sidebar, profile_panel, signup_panel, sub_panel, main_area, bottom_bar)

ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")
