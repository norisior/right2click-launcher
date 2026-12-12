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

## スタートアップ（自動起動）の登録・確認
`./install.sh` の実行時に `~/.config/autostart/right2click-launcher.desktop` が自動作成され、ログイン時に起動するよう登録されます。

自動起動しない場合や手動で登録したい場合は、以下の手順で設定してください。
1. **システム設定** ＞ **起動と終了** ＞ **自動起動** を開く
2. 一覧に **Right2Click Launcher** が表示されていれば登録済みです
3. 一覧にない場合は、画面下の **「＋ 追加...」＞「ログインスクリプトを追加...」** から `~/.config/right2click_launcher/my_launcher.py` を選択して追加します

## カスタマイズ方法（ボタンの追加・入れ替え）
ランチャー内の **「設定を編集」** ボタン、または画面右下のシステムトレイアイコンを右クリックして設定ファイル（`~/.config/right2click_launcher/config.json`）を開きます。

ファイルを編集して保存（`Ctrl + S`）すると、再起動なしで即座にボタン構成が反映されます。

```json
{
    "columns": 4,
    "rows": 4,
    "double_click_interval": 0.4,
    "buttons": [
        { "name": "Chrome", "cmd": "google-chrome", "icon": "google-chrome" },
        { "name": "ファイル", "cmd": "dolphin", "icon": "system-file-manager" },
        { "name": "よく使うフォルダ", "cmd": "dolphin ~/Downloads", "icon": "folder-download" },
        { "name": "設定を編集", "cmd": "kate ~/.config/right2click_launcher/config.json", "icon": "configure" }
    ]
}
```
- **`columns`**：横に並べるボタンの列数
- **`rows`**：縦に並べるボタンの行数（`0` にするとボタン数に合わせて自動調整）
- **`double_click_interval`**：右ダブルクリックと判定する最大間隔（秒）
- **`buttons`**：`name`（表示名）、`cmd`（実行コマンド）、`icon`（テーマアイコン名または画像パス）

## アンインストール
不要になった場合は、以下のコマンドで関連ファイルを削除できます。

```bash
pkill -f my_launcher.py
rm -rf ~/.config/right2click_launcher
rm -f ~/.config/autostart/right2click-launcher.desktop
```
※あわせて **システム設定** ＞ **ウィンドウの挙動** ＞ **ウィンドウのルール** から `Right2ClickLauncher` を削除してください。
