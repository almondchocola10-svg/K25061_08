from flask import Flask, request, render_template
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


# 5. 占いデータ送信先と占い結果表示画面（中身は次のステップで作る）
@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    name = request.form.get("name", "")
    birthday = request.form.get("birthday", "")
    return "受け取りました：名前={}，生年月日={}".format(name, birthday)


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)