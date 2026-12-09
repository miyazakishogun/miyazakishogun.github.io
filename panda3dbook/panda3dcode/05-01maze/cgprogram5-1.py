from panda3d.core import WindowProperties,DirectionalLight,AmbientLight
from panda3d.core import CollisionNode,CollisionSphere,CollisionBox,CollisionTraverser,CollisionHandlerPusher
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

    self.cam.setPos(1,-10,15)
    self.cam.lookAt(0,0,0)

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

    sphere0=self.loader.loadModel('object/sphere.obj',noCache=True)

    floor=cube0.copyTo(self.render)
    floor.setScale(8,8,0.2)
    floor.setPos(0,0,-0.1)

    # 衝突判定クラスの設定
    self.cTrav=CollisionTraverser()#3
    pusher=CollisionHandlerPusher()#4

    # 球の初期設定
    self.sphere1=sphere0.copyTo(self.render)
    self.sphere1.setPos(0,0,0.5)

    # 球の衝突判定の設定
    cnodesphere=CollisionNode('sphere')#5
    cnodesphere.addSolid(CollisionSphere(0,0,0,0.4))#6
    sphere1col=self.sphere1.attachNewNode(cnodesphere)#7
    self.cTrav.addCollider(sphere1col,pusher)#8
    pusher.addCollider(sphere1col,self.sphere1)#9

    #10 ステージの設定
    wall=[
      [1,1,1,1,1,1,1,1],
      [1,0,1,0,0,0,0,1],
      [1,0,1,0,0,1,1,1],
      [1,0,1,0,0,0,0,1],
      [1,0,1,0,0,0,0,1],
      [1,0,1,1,0,1,1,1],
      [1,0,0,0,0,0,0,1],
      [1,1,1,1,1,1,1,1]
    ]

    #☆ 壁の衝突判定の設定
    cnodebox=CollisionNode('box')#11
    cnodebox.addSolid(CollisionBox((0,0,0),0.5,0.5,0.5))#12
    for i in range(0,8):
      for j in range(0,8):
        if wall[i][j]==1:#13
          # 壁の初期設定
          wall1=cube0.copyTo(self.render)
          wall1.setPos(j-3.5,-(i-3.5),0.5)#14

          #15 壁の衝突判定の設定
          wall1.attachNewNode(cnodebox)

  # キーを押したら球を動かす！
  def keyup(self):
    x,y,z=self.sphere1.getPos()#1
    self.sphere1.setPos(x,y+0.25,z)#2
  def keydown(self):
    x,y,z=self.sphere1.getPos()#1
    self.sphere1.setPos(x,y-0.25,z)#2
  def keyleft(self):
    x,y,z=self.sphere1.getPos()#1
    self.sphere1.setPos(x-0.25,y,z)#2
  def keyright(self):
    x,y,z=self.sphere1.getPos()#1
    self.sphere1.setPos(x+0.25,y,z)#2

  def exit(self):
    self.taskMgr.remove(self.taskMgr.getAllTasks())
    self.destroy()

app=CGProgram() # メインクラスの内容を実行
app.run()
