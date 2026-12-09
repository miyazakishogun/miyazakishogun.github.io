from direct.showbase.ShowBase import ShowBase # ライブラリのインポート
from panda3d.core import DirectionalLight,AmbientLight

class CGProgram(ShowBase): # メインクラス
  def __init__(self): # コンストラクタ（初期設定）
    ShowBase.__init__(self) # 初期化

    self.exitFunc=self.exit # Escキーを押すと終了
    self.accept('escape',self.userExit)

    # アンビエント光源の設定
    light1=AmbientLight('light1')#1
    light1.setColor((0.2,0.2,0.2,1))#2
    light1=self.render.attachNewNode(light1)#3
    self.render.setLight(light1)#4

    # 平行光源の設定
    light2=DirectionalLight('light2')#5
    light2.setColor((0.8,0.8,0.8,1))#2
    light2=self.render.attachNewNode(light2)#3
    light2.setHpr(30,-60,0)#6
    self.render.setLight(light2)#4
    
    # 物体の読み込み
    object=self.loader.loadModel('object/axis.obj',noCache=True)
    object.reparentTo(self.render)

  def exit(self): # 終了処理
    self.taskMgr.remove(self.taskMgr.getAllTasks())
    self.destroy()

app=CGProgram() # メインクラスの内容を実行
app.run()
