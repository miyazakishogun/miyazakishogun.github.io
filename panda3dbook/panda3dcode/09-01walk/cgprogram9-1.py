from panda3d.core import WindowProperties,DirectionalLight,AmbientLight
from direct.interval.IntervalGlobal import Sequence
from direct.showbase.ShowBase import ShowBase

class CGProgram(ShowBase): # メインクラス
  def __init__(self): # コンストラクタ（初期設定）
    ShowBase.__init__(self)

    self.exitFunc=self.exit
    self.accept('escape',self.userExit)

    properties=WindowProperties()
    properties.setSize(640,480)
    self.win.requestProperties(properties)

    self.disableMouse()

    self.cam.setPos(1,-20,10)
    self.cam.lookAt(0,0,0)

    light1=AmbientLight('light1')
    light1.setColor((0.2,0.2,0.2,1))
    light1=self.render.attachNewNode(light1)
    self.render.setLight(light1)

    light2=DirectionalLight('light2')
    light2.setColor((0.8,0.8,0.8,1))
    light2=self.render.attachNewNode(light2)
    light2.setHpr(30,-60,0)
    self.render.setLight(light2)
    
    axis=self.loader.loadModel('object/axis.obj',noCache=True)
    axis.reparentTo(self.render)

    cube0=self.loader.loadModel('object/cube.obj',noCache=True)

    floor=cube0.copyTo(self.render)
    floor.setScale(10,10,0.2)
    floor.setPos(0,0,-0.1)

    # 形状ファイルの読み込み（頭）
    head0=self.loader.loadModel('object/head.obj',noCache=True)

    # 形状ファイルの読み込み（胴体）
    body0=self.loader.loadModel('object/body.obj',noCache=True)

    # 形状ファイルの読み込み（手足）
    armleg0=self.loader.loadModel('object/armleg.obj',noCache=True)

    # 胴体の設定
    body=body0.copyTo(self.render)#1
    body.setPos(0,0,1.6)

    # 頭の設定
    head=head0.copyTo(body)#2
    head.setPos(0,0,0.2)

    # 左の上腕の設定
    armleftup=armleg0.copyTo(body)#3
    armleftup.setPos(-0.3,0,0)

    # 左の前腕の設定
    armleftdown=armleg0.copyTo(armleftup)#4
    armleftdown.setPos(0,0,-0.4)

    # 右の上腕の設定
    armrightup=armleg0.copyTo(body)#5
    armrightup.setPos(0.3,0,0)

    # 右の前腕の設定
    armrightdown=armleg0.copyTo(armrightup)#6
    armrightdown.setPos(0,0,-0.4)

    # 左の大腿の設定
    legleftup=armleg0.copyTo(body)#7
    legleftup.setPos(-0.1,0,-0.8)

    # 左の下腿の設定
    legleftdown=armleg0.copyTo(legleftup)#8
    legleftdown.setPos(0,0,-0.4)

    # 右の大腿の設定
    legrightup=armleg0.copyTo(body)#9
    legrightup.setPos(0.1,0,-0.8)

    # 右の下腿の設定
    legrightdown=armleg0.copyTo(legrightup)#10
    legrightdown.setPos(0,0,-0.4)

    #11 左の肩の回転アニメーションの設定と実行
    armleftup.setHpr(0,-30,0)
    Sequence(
      armleftup.hprInterval(1,(0,30,0)),
      armleftup.hprInterval(1,(0,-30,0))
      ).loop()

    #12 左の肘の回転アニメーションの設定と実行
    armleftdown.setHpr(0,0,0)
    Sequence(
      armleftdown.hprInterval(1,(0,30,0)),
      armleftdown.hprInterval(1,(0,0,0))
      ).loop()

    #13 右の肩の回転アニメーションの設定と実行
    armrightup.setHpr(0,30,0)
    Sequence(
      armrightup.hprInterval(1,(0,-30,0)),
      armrightup.hprInterval(1,(0,30,0))
      ).loop()

    #14 右の肘の回転アニメーションの設定と実行
    armrightdown.setHpr(0,30,0)
    Sequence(
      armrightdown.hprInterval(1,(0,0,0)),
      armrightdown.hprInterval(1,(0,30,0))
      ).loop()

    #15 左の股関節の回転アニメーションの設定と実行
    legleftup.setHpr(0,30,0)
    Sequence(
      legleftup.hprInterval(1,(0,-30,0)),
      legleftup.hprInterval(1,(0,30,0))
      ).loop()

    #16 左の膝の回転アニメーションの設定と実行
    legleftdown.setHpr(0,0,0)
    Sequence(
      legleftdown.hprInterval(1,(0,-30,0)),
      legleftdown.hprInterval(1,(0,0,0))
      ).loop()

    #17 右の股関節の回転アニメーションの設定と実行
    legrightup.setHpr(0,-30,0)
    Sequence(
      legrightup.hprInterval(1,(0,30,0)),
      legrightup.hprInterval(1,(0,-30,0))
      ).loop()

    #18 右の膝の回転アニメーションの設定と実行
    legrightdown.setHpr(0,-30,0)
    Sequence(
      legrightdown.hprInterval(1,(0,0,0)),
      legrightdown.hprInterval(1,(0,-30,0))
      ).loop()

    #19 体全体の平行移動・回転アニメーションの設定と実行
    body.setPos(5,-5,1.6)
    Sequence(
      body.posInterval(5,(5,5,1.6)),
      body.hprInterval(1,(90,0,0)),
      body.posInterval(5,(-5,5,1.6)),
      body.hprInterval(1,(180,0,0)),
      body.posInterval(5,(-5,-5,1.6)),
      body.hprInterval(1,(270,0,0)),
      body.posInterval(5,(5,-5,1.6)),
      body.hprInterval(1,(360,0,0))
      ).loop()

  def exit(self):
    self.taskMgr.remove(self.taskMgr.getAllTasks())
    self.destroy()

app=CGProgram() # メインクラスの内容を実行
app.run()
