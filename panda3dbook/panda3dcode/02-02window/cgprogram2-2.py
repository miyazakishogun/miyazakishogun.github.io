# ライブラリのインポート
from direct.showbase.ShowBase import ShowBase

# メインクラス
class CGProgram(ShowBase):#1
  # コンストラクタ（初期設定）
  def __init__(self):#2
    # 初期化（スーパークラスのコンストラクタの呼び出し）
    ShowBase.__init__(self)#3

    # Escキーを押すと終了
    self.exitFunc=self.exit#4
    self.accept('escape',self.userExit)#5

  # 終了処理
  def exit(self):#6
    # 実行中のタスク削除とウィンドウの破棄
    self.taskMgr.remove(self.taskMgr.getAllTasks())#7
    self.destroy()#8

# メインクラスの内容を実行
app=CGProgram()#9
app.run()#10
