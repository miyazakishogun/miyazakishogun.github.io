from panda3d.core import WindowProperties,DirectionalLight,AmbientLight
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

    #3 キーボードハンドラの設定
    self.accept('arrow_up',self.keyup)
    self.accept('arrow_up-repeat',self.keyup)
    self.accept('arrow_down',self.keydown)
    self.accept('arrow_down-repeat',self.keydown)
    self.accept('arrow_left',self.keyleft)
    self.accept('arrow_left-repeat',self.keyleft)
    self.accept('arrow_right',self.keyright)
    self.accept('arrow_right-repeat',self.keyright)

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
    floor.setScale(8,8,0.2)
    floor.setPos(0,0,-0.1)

    # 立方体の初期設定
    self.cube1=cube0.copyTo(self.render)
    self.cube1.setPos(0,0,0.5)

    # カメラの設定
    self.cam.reparentTo(self.cube1)#4
    self.cam.setPos(-10,0,5)
    self.cam.lookAt(0,0,0)

  # キーを押したら立方体を動かす
  def keyup(self):
    self.cube1.setPos(self.cube1,0.1,0,0)#1
  def keydown(self):
    self.cube1.setPos(self.cube1,-0.1,0,0)
  def keyleft(self):
    self.cube1.setHpr(self.cube1,1,0,0)#2
  def keyright(self):
    self.cube1.setHpr(self.cube1,-1,0,0)

  def exit(self):
    self.taskMgr.remove(self.taskMgr.getAllTasks())
    self.destroy()

app=CGProgram() # メインクラスの内容を実行
app.run()
