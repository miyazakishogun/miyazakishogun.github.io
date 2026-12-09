from panda3d.core import WindowProperties,DirectionalLight,AmbientLight # ライブラリのインポート
from direct.showbase.ShowBase import ShowBase
from direct.interval.IntervalGlobal import Sequence

class CGProgram(ShowBase): # メインクラス
  def __init__(self): # コンストラクタ（初期設定）
    ShowBase.__init__(self) # 初期化

    self.exitFunc=self.exit # Escキーを押すと終了
    self.accept('escape',self.userExit)

    # ウィンドウのサイズの設定
    properties=WindowProperties()#1
    properties.setSize(640,480)#2
    self.win.requestProperties(properties)#3

    #4 マウスによる視点変更を禁止
    self.disableMouse()

    # カメラの設定
    self.cam.setPos(1,-10,15)#5
    self.cam.lookAt(0,0,0)#6

    light1=AmbientLight('light1') # アンビエント光源の設定
    light1.setColor((0.2,0.2,0.2,1))
    light1=self.render.attachNewNode(light1)
    self.render.setLight(light1)

    light2=DirectionalLight('light2') # 平行光源の設定
    light2.setColor((0.8,0.8,0.8,1))
    light2=self.render.attachNewNode(light2)
    light2.setHpr(30,-60,0)
    self.render.setLight(light2)
    
    axis=self.loader.loadModel('object/axis.obj',noCache=True) # 形状ファイルの読み込み（座標軸）
    axis.reparentTo(self.render)

    cube0=self.loader.loadModel('object/cube.obj',noCache=True) # 形状ファイルの読み込み（立方体）

    # 床の作成
    floor=cube0.copyTo(self.render)#7
    floor.setScale(8,8,0.2)#8
    floor.setPos(0,0,-0.1)#9

    cube1=cube0.copyTo(self.render) # 立方体の初期設定
    cube1.setPos(-4,-4,0.5)

    #10 立方体のアニメーションの設定
    cube1anime=Sequence(
      cube1.posInterval(5,(4,-4,0.5)),
      cube1.hprInterval(1,(90,0,0)),
      cube1.posInterval(5,(4,4,0.5)),
      cube1.hprInterval(1,(180,0,0)),
      cube1.posInterval(5,(-4,4,0.5)),
      cube1.hprInterval(1,(270,0,0)),
      cube1.posInterval(5,(-4,-4,0.5)),
      cube1.hprInterval(1,(360,0,0)))#10

    # アニメーション実行
    cube1anime.loop()#11

  def exit(self): # 終了処理
    # 実行中のタスク削除とウィンドウの破棄
    self.taskMgr.remove(self.taskMgr.getAllTasks())
    self.destroy()

app=CGProgram() # メインクラスの内容を実行
app.run()
