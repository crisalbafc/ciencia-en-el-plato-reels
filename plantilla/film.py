import json, subprocess, sys, os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
TIM = json.load(open(os.path.join(HERE, "tim.json")))
FPS = 30

def run(mode, arg):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.add_init_script(f"window.__TIM = {json.dumps(TIM)};")
        hp = os.path.join(HERE, "hook.json")   # ["LÍNEA 1", "LÍNEA 2"] del gancho
        if os.path.exists(hp): pg.add_init_script(f"window.__HOOK = {json.dumps(json.load(open(hp)), ensure_ascii=False)};")
        pg.goto("file://" + os.path.join(HERE, sys.argv[-1] if sys.argv[-1].endswith(".html") else "reel.html"))
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        if mode == "stills":
            for t in arg:
                pg.evaluate(f"render({t})")
                pg.screenshot(path=os.path.join(HERE, f"still_{t}.png"))
        else:
            n = int(round(TIM["dur"] * FPS))
            tmp = arg[:-4] + ".tmp.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg",
                "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
            for i in range(n):
                pg.evaluate(f"render({i / FPS})")
                ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close()
            if ff.wait() == 0: os.replace(tmp, arg)
        b.close()

if __name__ == "__main__":
    if sys.argv[1] == "stills": run("stills", [float(x) for x in sys.argv[2:] if not x.endswith(".html")])
    else: run("video", sys.argv[2])
