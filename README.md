# Right2Click Launcher
KDE Plasma (Wayland / X11) 向けの右ダブルクリック起動カスタムランチャーです。

## インストール（Debian / Ubuntu系）
```bash
git clone https://github.com/norisior/right2click-launcher.git
cd right2click-launcher
./install.sh
```

## KDE Plasma (Wayland) での設定
1. **システム設定** ＞ **ウィンドウの挙動** ＞ **ウィンドウのルール** ＞ **新規追加...**
2. **ウィンドウタイトル**：`完全一致` → `Right2ClickLauncher`
3. **プロパティを追加...** ＞ **初期配置** → **`カーソル下`** に設定して適用後、再起動
