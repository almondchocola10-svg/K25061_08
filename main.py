from flask import Flask, request, render_template
from datetime import datetime  # 日付を扱うためのライブラリ
import random  # ランダムデータ作成のためのライブラリ

app = Flask(__name__)


# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():
    # 名前を受け取る（空なら「名無しさん」）
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    # 手を受け取る（選んでいなければ None）
    hand = request.form.get("hand", None)

    # CPU の手をランダムに決める
    cpu = random.choice(["rock", "scissor", "paper"])

    # 接待モード：CPU が必ず負ける
    is_settai = request.form.get("is_settai")
    if is_settai:
        if hand is None:
            hand = "rock"  # 後出しでもグーを出したことにする
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"

    # 勝ったかどうか（最初は False にしておき、勝ったときだけ True にする）
    is_win = False

    # じゃんけん処理
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)


# 4. 占いアプリの入力フォーム
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


# 占い結果（1〜5）ごとのメッセージ
URANAI_MESSAGES = {
    5: "絶好調！思い切ってチャレンジすると良い結果が出そうです。",
    4: "好調です。人と話すとうれしいことがありそうです。",
    3: "まずまずの一日。いつもどおりのペースで進めましょう。",
    2: "少しつまずきやすい日。確認を丁寧にすると安心です。",
    1: "今日はゆっくり休むのが吉。早めに寝ましょう。",
}


# 5. 占いデータ送信先と占い結果表示画面
@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    # 名前を受け取る（前後の空白は取り除く）
    name = request.form.get("name", "").strip()
    # 生年月日を受け取る（"2005-04-01" のような文字列）
    birthday_str = request.form.get("birthday", "")

    # 入力不備のチェック
    try:
        if not name:
            raise ValueError("名前が未入力")
        # 日付に変換できなければ ValueError になる（未入力の場合も同じ）
        birth_date = datetime.strptime(birthday_str, "%Y-%m-%d")
    except ValueError:
        return render_template('uranai_play.html',
                               name=name,
                               rank=1,
                               message="入力不備で占えませんでした")

    # 今日の日付と生年月日を yyyyMMdd の数字にする
    today_int = int(datetime.now().strftime("%Y%m%d"))
    birth_int = int(birth_date.strftime("%Y%m%d"))

    # 計算：|今日 - 生年月日| × 名前の文字数 を 5 で割った余りを番号として使う
    results_table = [5, 1, 3, 2, 4]
    diff = abs(today_int - birth_int)
    index = (diff * len(name)) % 5
    rank = results_table[index]

    return render_template('uranai_play.html',
                           name=name,
                           rank=rank,
                           message=URANAI_MESSAGES[rank])


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)