<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <title>Python実行テスト</title>
  <!-- PyScriptの読み込み -->
  <link rel="stylesheet" href="https://pyscript.net">
  <script type="module" src="https://pyscript.net"></script>
</head>
<body>
  <h1>ブラウザでPython</h1>
  
  <!-- 入力欄とボタン -->
  <input type="text" id="user-input" placeholder="文字を入力">
  <button py-click="run_python">実行</button>
  
  <!-- 結果を表示する場所 -->
  <p id="result"></p>

  <!-- ここにPythonコードを書く -->
  <script type="py">
    from pyscript import document
import random

quiz_bank = {
    "生ゴミ": "可燃物",
    "木くず": "可燃物",
    "破れた衣類": "可燃物",
    "マニキュアの中身": "可燃物",
    "ゴム手袋": "可燃物",
    "蝙蝠(こうもり)": "可燃物",
    "アサリ": "可燃物",
    "鉛筆": "可燃物",
    "プラスチック製スプーン": "可燃物",
    "貴金属のアクセサリー": "不燃物",
    "電球": "不燃物",
    "包丁": "不燃物",
    "ハウルの動く城": "処理困難物",
    "使い捨てカイロ": "可燃物",
    "革靴": "可燃物",
    "CD・DVD": "可燃物",
    "食用油（固めたもの）": "可燃物",
    "お茶碗": "不燃物",
    "傘": "不燃物",
    "アルミホイル": "不燃物",
    "化粧品のびん": "不燃物",
    "ジュースのアルミ缶": "缶と瓶",
    "ジャムの空きびん": "缶と瓶",
    "缶詰の空き缶": "缶と瓶",
    "ドリンク剤のびん": "缶と瓶",
    "お菓子のスチール缶": "缶と瓶",
    "お茶のペットボトル": "ペットボトル",
    "しょうゆのペットボトル": "ペットボトル",
    "炭酸飲料のペットボトル": "ペットボトル",
    "みりんのペットボトル": "ペットボトル",
    "お菓子の外袋（プラマークあり）": "プラスチック",
    "ペットボトルのフタ": "プラスチック",
    "カップ麺の容器（洗ったもの）": "プラスチック",
    "食品トレイ（発泡スチロール）": "プラスチック",
    "シャンプーのボトル": "プラスチック",
    "自転車": "粗大ゴミ",
    "ソファー": "粗大ゴミ",
    "学習机": "粗大ゴミ",
    "タンス": "粗大ゴミ",
    "消火器": "処理困難物",
    "自動車のタイヤ": "処理困難物",
    "ピアノ": "処理困難物",
    "原付バイク": "処理困難物",
}

# --- 追加した設定 ---
target_correct = 3  # クリアに必要な正解数（ここを変えると回数を変更できます）
correct_count = 0  # 現在の正解数を数える変数
# --------------------

print("ゴミの分別クイズ！！")
print(" ")
print("分別の種類は、可燃物、不燃物、缶と瓶、ペットボトル、プラスチック、")
print("粗大ゴミ、処理困難物の7つだよ！！")
print(f"【目標】{target_correct}回正解するとクリア！")
print(" ")

# 正解数が目標に達するまで繰り返す（問題がなくなった場合も終了）
while correct_count < target_correct and len(quiz_bank) > 0:
    current_question = random.choice(list(quiz_bank.keys()))
    correct_answer = quiz_bank[current_question]
    del quiz_bank[current_question]  # 出題した問題を削除して重複を防ぐ

    print("----------------------------------------")
    print(f"問題: {current_question}")
    print(" ")

    user_answer = input("あなたの答えを入力してください: ")
    final_user_answer = user_answer.strip()

    if final_user_answer == correct_answer:
        correct_count += 1  # 正解数を1増やす
        print("✨ 正解！おめでとうございます！ ✨")
        print(f"（現在の正解数: {correct_count} / {target_correct}）")
    else:
        print("❌ 残念！不正解です。")
        print(f"正解は「 {correct_answer} 」でした。")
        print(f"（現在の正解数: {correct_count} / {target_correct}）")

    print(" ")

# ループを抜けたらクリアメッセージを表示
print("========================================")
print(f"🎉🎉 おめでとう！{target_correct}回正解したのでゲームクリア！！ 🎉🎉")
print("========================================")


    def run_python(event):
        # 入力欄から文字を取得
        text = document.querySelector("#user-input").value
        # 画面に結果を表示
        document.querySelector("#result").innerText = f"入力された文字: {text}"
  </script>
</body>
</html>
