
from direct.showbase.ShowBase import ShowBase # ライブラリのインポート

class CGProgram(ShowBase): # メインクラス
  def __init__(self): # コンストラクタ（初期設定）
    ShowBase.__init__(self) # 初期化

    self.exitFunc=self.exit # Escキーを押すと終了
    self.accept('escape',self.userExit)

    # 物体の読み込み
    object=self.loader.loadModel('Hutyakiti_hatON_lowVer.fbx',noCache=True)#1
    object.setTransparency(True)#2
    object.reparentTo(self.render)#3

  def exit(self): # 終了処理
    self.taskMgr.remove(self.taskMgr.getAllTasks())
    self.destroy()

app=CGProgram() # メインクラスの内容を実行
app.run()
