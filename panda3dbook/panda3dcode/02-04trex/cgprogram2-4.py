from direct.showbase.ShowBase import ShowBase # ライブラリのインポート
from direct.actor.Actor import Actor

class CGProgram(ShowBase): # メインクラス
  def __init__(self): # コンストラクタ（初期設定）
    ShowBase.__init__(self) # 初期化

    self.exitFunc=self.exit # Escキーを押すと終了
    self.accept('escape',self.userExit)
    
    # 物体の読み込み
    self.trex=Actor('trex/trex.egg',{
      'run':'trex/trex-run.egg'
    })#1
    self.trex.reparentTo(self.render)

    # アニメーションの実行
    self.trex.loop('run')#2

  def exit(self): # 終了処理
    self.taskMgr.remove(self.taskMgr.getAllTasks())
    self.destroy()

app=CGProgram() # メインクラスの内容を実行
app.run()
