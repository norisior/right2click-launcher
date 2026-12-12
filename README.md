# Right2Click Launcher
KDE Plasma (Wayland / X11) 向けの右ダブルクリック起動カスタムランチャーです。

## インストール（Debian / Ubuntu系）
```bash
git clone https://github.com
cd right2click-launcher
./install.sh
```

## KDE Plasma (Wayland) での設定
1. **システム設定** ＞ **ウィンドウの挙動** ＞ **ウィンドウのルール** ＞ **新規追加...**
2. **ウィンドウタイトル**：`完全一致` → `Right2ClickLauncher`
3. **プロパティを追加...** ＞ **初期配置** → **`カーソル下`** に設定して適用後、再起動

## スタートアップ（自動起動）の登録・確認
`./install.sh` の実行時に `~/.config/autostart/right2click-launcher.desktop` が自動作成され、ログイン時に起動するよう登録されます。

自動起動しない場合や手動で登録したい場合は、以下の手順で設定してください。
1. **システム設定** ＞ **起動と終了** ＞ **自動起動** を開く
2. 一覧に **Right2Click Launcher** が表示されていれば登録済みです
3. 一覧にない場合は、画面下の **「＋ 追加...」＞「ログインスクリプトを追加...」** から `~/.config/right2click_launcher/my_launcher.py` を選択して追加します
