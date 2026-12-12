import sys, os, json, time, threading, subprocess, evdev
from evdev import ecodes
from PyQt6.QtWidgets import QApplication, QWidget, QGridLayout, QPushButton, QSystemTrayIcon, QMenu, QInputDialog
from PyQt6.QtCore import Qt, pyqtSignal, QObject, QFileSystemWatcher, QSize
from PyQt6.QtGui import QCursor, QIcon, QAction

CDIR = os.path.expanduser("~/.config/right2click_launcher")
CPATH = os.path.join(CDIR, "config.json")
DEF = {
    "columns": 4,
    "rows": 4,
    "double_click_interval": 0.4,
    "buttons": [
        {"name": "Chrome", "cmd": "google-chrome", "icon": "google-chrome"},
        {"name": "ファイル", "cmd": "dolphin", "icon": "system-file-manager"},
        {"name": "端末", "cmd": "konsole", "icon": "utilities-terminal"},
        {"name": "テキスト", "cmd": "kate", "icon": "kate"},
        {"name": "システム設定", "cmd": "systemsettings", "icon": "preferences-system"},
        {"name": "電卓", "cmd": "kcalc", "icon": "accessories-calculator"},
        {"name": "スクショ", "cmd": "spectacle", "icon": "spectacle"},
        {"name": "画像ビューア", "cmd": "gwenview", "icon": "gwenview"},
        {"name": "ダウンロード", "cmd": "dolphin ~/Downloads", "icon": "folder-download"},
        {"name": "ドキュメント", "cmd": "dolphin ~/Documents", "icon": "folder-documents"},
        {"name": "空きスロット1", "cmd": "", "icon": "list-add"},
        {"name": "空きスロット2", "cmd": "", "icon": "list-add"},
        {"name": "空きスロット3", "cmd": "", "icon": "list-add"},
        {"name": "空きスロット4", "cmd": "", "icon": "list-add"},
        {"name": "空きスロット5", "cmd": "", "icon": "list-add"},
        {"name": "設定を編集", "cmd": f"kate {CPATH}", "icon": "configure"}
    ]
}
def load_cfg():
    os.makedirs(CDIR, exist_ok=True)
    if not os.path.exists(CPATH):
        with open(CPATH, "w", encoding="utf-8") as f: json.dump(DEF, f, indent=4, ensure_ascii=False)
    try:
        with open(CPATH, "r", encoding="utf-8") as f: return json.load(f)
    except Exception: return DEF

class Monitor(QObject):
    trig = pyqtSignal()
    def __init__(self):
        super().__init__()
        self.iv, self.last, self.lock, self.seen = 0.4, 0, threading.Lock(), set()
    def start(self): threading.Thread(target=self.scan, daemon=True).start()
    def scan(self):
        while True:
            for d in evdev.list_devices():
                if d not in self.seen:
                    try:
                        dev = evdev.InputDevice(d)
                        if ecodes.BTN_RIGHT in dev.capabilities().get(ecodes.EV_KEY, []):
                            self.seen.add(d)
                            threading.Thread(target=self.listen, args=(dev, d), daemon=True).start()
                    except Exception: pass
            time.sleep(2)
    def listen(self, dev, d):
        try:
            for e in dev.read_loop():
                if e.type == ecodes.EV_KEY and e.code == ecodes.BTN_RIGHT and e.value == 1:
                    with self.lock:
                        now = time.time()
                        if now - self.last < self.iv: self.trig.emit(); self.last = 0
                        else: self.last = now
        except Exception: pass
        finally: self.seen.discard(d)

class AppWin(QWidget):
    def __init__(self, m):
        super().__init__()
        self.m = m
        self.setWindowTitle("Right2ClickLauncher")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool)
        self.g = QGridLayout(self); self.reload()
        self.w = QFileSystemWatcher([CPATH]); self.w.fileChanged.connect(self.on_chg)
    def on_chg(self):
        if os.path.exists(CPATH) and CPATH not in self.w.files(): self.w.addPath(CPATH)
        self.reload()
    def reload(self):
        cfg = load_cfg(); self.m.iv = float(cfg.get("double_click_interval", 0.4))
        cols = max(1, int(cfg.get("columns", 3)))
        while self.g.count():
            w = self.g.takeAt(0).widget()
            if w: w.deleteLater()
        for i, b in enumerate(cfg.get("buttons", [])):
            btn = QPushButton(b.get("name", "")); btn.setMinimumSize(110, 40)
            ic = b.get("icon", "")
            if ic: btn.setIcon(QIcon.fromTheme(ic) if not os.path.exists(ic) else QIcon(ic)); btn.setIconSize(QSize(20, 20))
            btn.clicked.connect(lambda _, c=b.get("cmd", ""): (subprocess.Popen(c, shell=True) if c else None, self.hide()))
            self.g.addWidget(btn, i // cols, i % cols)
        self.adjustSize()
    def adjust_iv(self):
        cfg = load_cfg()
        val, ok = QInputDialog.getDouble(None, "間隔調整", "右ダブルクリック判定時間（秒）:", float(cfg.get("double_click_interval", 0.4)), 0.1, 2.0, 2)
        if ok:
            cfg["double_click_interval"] = round(val, 2)
            with open(CPATH, "w", encoding="utf-8") as f: json.dump(cfg, f, indent=4, ensure_ascii=False)
            self.m.iv = round(val, 2)
    def popup(self): self.move(QCursor.pos()); self.show(); self.activateWindow()
    def changeEvent(self, e):
        if e.type() == e.Type.ActivationChange and not self.isActiveWindow(): self.hide()

if __name__ == "__main__":
    app = QApplication(sys.argv); app.setQuitOnLastWindowClosed(False)
    m = Monitor(); w = AppWin(m); m.trig.connect(w.popup); m.start()
    tray = QSystemTrayIcon(QIcon.fromTheme("utilities-terminal"), parent=app)
    menu = QMenu()
    a1 = QAction("ランチャーを開く", menu); a1.triggered.connect(w.popup)
    a2 = QAction("ダブルクリック間隔の調整...", menu); a2.triggered.connect(w.adjust_iv)
    a3 = QAction("設定を編集", menu); a3.triggered.connect(lambda: subprocess.Popen(f"kate {CPATH}", shell=True))
    a4 = QAction("終了", menu); a4.triggered.connect(app.quit)
    menu.addActions([a1, a2, a3, a4]); tray.setContextMenu(menu); tray.show()
    sys.exit(app.exec())
