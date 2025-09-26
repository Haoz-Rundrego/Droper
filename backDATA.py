import json

def load(filename = "stats.json"):
    with open (filename,"r",encoding="utf-8") as loader:
        return json.load(loader)
def save(name,filename):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(name, f, indent=2, ensure_ascii=False)

JSON = load("data.json")

def backup():
    JSON[0]["money"] = 15000
    JSON[0]["SECOND"] = 0
    JSON[0]["MINUTE"] = 45
    JSON[0]["HOUR"] = 0
    JSON[0]["colect1"] = 0
    JSON[0]["colect2"] = 0
    JSON[0]["colect3"] = 0 
    JSON[0]["colect4"] = 0
    JSON[0]["colect1_title"] = "1 minute: +500"
    JSON[0]["colect2_title"] = "5 minute: +2500"
    JSON[0]["colect3_title"] = "10 minute: +10000"
    JSON[0]["colect4_title"] = "30 minute: +50000"

    JSON[1]["droper_first"]= 1
    JSON[1]["texture"]= "asets/Image/dropers/Droper.png"
    JSON[1]["block"] = "asets/Image/ore/EmeraldCrystal.png"
    JSON[1]["lvl"]= 1
    JSON[1]["status"]= "False"
    JSON[1]["price"]= 1000
    JSON[1]["pay"]= 10
    JSON[1]["upgrade"]= 1500
    JSON[1]["buy_title"]= "dropper #1: 1000"

    JSON[2]["droper_second"]= 1
    JSON[2]["texture"]= "asets/Image/dropers/Droper4.png"
    JSON[2]["block"] = "asets/Image/ore/RubyCrystal.png"
    JSON[2]["lvl"]= 1
    JSON[2]["status"]= "False"
    JSON[2]["price"]= 2500
    JSON[2]["pay"]= 25
    JSON[2]["upgrade"]= 5000
    JSON[2]["buy_title"]= "dropper #2: 2500"

    JSON[3]["droper_thirdth"]= 1
    JSON[3]["texture"]= "asets/Image/dropers/Droper2.png"
    JSON[3]["block"] = "asets/Image/ore/AmetistCrystal.png"
    JSON[3]["lvl"]= 1
    JSON[3]["status"]= "False"
    JSON[3]["price"]= 10000
    JSON[3]["pay"]= 100
    JSON[3]["upgrade"]= 3000
    JSON[3]["buy_title"]= "dropper #3: 10000"

    JSON[4]["droper_fourth"]= 1
    JSON[4]["texture"]= "asets/Image/dropers/Droper3.png"
    JSON[4]["block"] = "asets/Image/ore/EnergyCrystal.png"
    JSON[4]["lvl"]= 1
    JSON[4]["status"]= "False"
    JSON[4]["price"]= 50000
    JSON[4]["pay"]= 1000
    JSON[4]["upgrade"]= 75000
    JSON[4]["buy_title"]= "dropper #4: 50000"
    
    save(JSON,"data.json")
backup()