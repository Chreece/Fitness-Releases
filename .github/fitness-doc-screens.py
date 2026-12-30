import os, re, time, subprocess, xml.etree.ElementTree as ET
from pathlib import Path
out=Path("docs/screenshots/candidates")
def adb(*args, timeout=30):
    return subprocess.check_output(["adb",*args], timeout=timeout)
def ui():
    for _ in range(4):
        try:
            adb("shell","uiautomator","dump","/sdcard/fitness-doc.xml",timeout=30)
            root=ET.fromstring(adb("shell","cat","/sdcard/fitness-doc.xml"))
            nodes=list(root.iter("node"))
            print("Visible UI:", " | ".join(x.get("text") or x.get("content-desc") or "" for x in nodes if x.get("text") or x.get("content-desc"))[:3000],flush=True)
            return nodes
        except Exception as e:
            print("UI retry:",type(e).__name__,flush=True);time.sleep(2)
    return []
def tap(*names):
    nodes=ui()
    for name in names:
        for x in nodes:
            if name.casefold() in [(x.get("text") or "").casefold(),(x.get("content-desc") or "").casefold()]:
                coords=list(map(int,re.findall(r"\d+",x.get("bounds",""))))
                if len(coords)==4:
                    a,b,c,d=coords
                    if a<c and b<d:
                        adb("shell","input","tap",str((a+c)//2),str((b+d)//2))
                        time.sleep(2.5)
                        return True
    return False
def snap(name):
    nodes=ui()
    if not any((x.get("package") or "").startswith("org.chreece.fitness") for x in nodes):
        print("Skipping non-Fitness screen",name,flush=True);return False
    data=adb("exec-out","screencap","-p")
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        (out/(name+".png")).write_bytes(data)
        print("Captured",name,len(data),flush=True);return True
    return False
def back():
    adb("shell","input","keyevent","4");time.sleep(1.5)
time.sleep(20)
# A fresh APK might initialize its local store for a few seconds.
for _ in range(8):
    nodes=ui()
    strings=[(x.get("text") or x.get("content-desc") or "").lower() for x in nodes]
    if any("welcome to fitness" in s or "not now" in s or "next dashboard" in s for s in strings):break
    time.sleep(4)
# Keep setup private and offline. Grant no additional permissions.
tap("Don't allow","Deny","Not now") if any("allow" in s for s in strings) else None
snap("01-welcome")
tap("Not now","Continue later","Close")
time.sleep(5)
snap("02-overview")
# Navigate each built-in dashboard without entering any account or device credentials.
for i in range(3,10):
    if not tap("Next dashboard"):break
    time.sleep(3)
    snap(f"{i:02d}-dashboard")
# Pick local-only menus while leaving recording and actual devices untouched.
if tap("Settings"):
    snap("10-menu")
    if tap("My devices"):
        snap("11-devices")
    elif tap("Workout calendar"):
        snap("11-calendar")
    else:back()
# Return to the primary overview.
for _ in range(2):
    back()
if tap("Profile settings","Profile"):
    snap("12-profile-settings")
    if tap("Exercises"):
        snap("13-exercises")
    elif tap("7-day plan","Long-term programs"):
        snap("13-planner")
print("Screenshots:",[p.name for p in out.glob("*.png")],flush=True)
