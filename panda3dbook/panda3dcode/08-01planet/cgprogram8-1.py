import math
from panda3d.core import WindowProperties,DirectionalLight,AmbientLight
from panda3d.core import LineSegs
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

    self.cam.setPos(4,-40,60)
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
    floor.setScale(16,16,0.2)
    floor.setPos(0,0,-0.1)

    # 全体の中心を作成
    center=self.render.attachNewNode('center')#7
    center.setPos(0,0,0.5)

    #7 地球の公転の中心を作成
    cube1rot=center.attachNewNode('cube1rot')

    # 地球を作成
    cube1=cube0.copyTo(cube1rot)
    cube1.setPos(5,0,0)

    #7 月の公転の中心を作成
    cube2rot=cube1.attachNewNode('cube2rot')

    # 月を作成
    cube2=cube0.copyTo(cube2rot)
    cube2.setPos(2,0,0)

    #7 火星の公転の中心を作成
    cube3rot=center.attachNewNode('cube3rot')

    # 火星を作成
    cube3=cube0.copyTo(cube3rot)
    cube3.setPos(15,0,0)

    #7 フォボスの公転の中心を作成
    cube4rot=cube3.attachNewNode('cube4rot')

    # フォボスを作成
    cube4=cube0.copyTo(cube4rot)
    cube4.setPos(3,0,0)

    #7 ダイモスの公転の中心を作成
    cube5rot=cube3.attachNewNode('cube5rot')

    # ダイモスを作成
    cube5=cube0.copyTo(cube5rot)
    cube5.setPos(6,0,0)

    # 回転アニメーションの設定と実行
    cube1rot.hprInterval(10,(360,0,0)).loop()
    cube2rot.hprInterval(5,(360,0,0)).loop()
    cube3rot.hprInterval(12,(360,0,0)).loop()
    cube4rot.hprInterval(9,(360,0,0)).loop()
    cube5rot.hprInterval(6,(360,0,0)).loop()

    # 地球の公転の軌跡を描画
    line1=LineSegs()#1
    line1.setThickness(2)#2
    line1.setColor((0,0,0,1))#3
    r=5
    line1.moveTo(r,0,0)#4
    for a in range(10,360,10):
      # 円の描画
      x=math.cos(math.radians(a))
      y=math.sin(math.radians(a))
      line1.drawTo(r*x,r*y,0)#5
    line1.drawTo(r,0,0)#5
    cube1rot.attachNewNode(line1.create())#6

    # 月の公転の軌跡を描画
    line2=LineSegs()#1
    line2.setThickness(2)#2
    line2.setColor((0,0,0,1))#3
    r=2
    line2.moveTo(r,0,0)#4
    for a in range(10,360,10):
      # 円の描画
      x=math.cos(math.radians(a))
      y=math.sin(math.radians(a))
      line2.drawTo(r*x,r*y,0)#5
    line2.drawTo(r,0,0)#5
    cube2rot.attachNewNode(line2.create())#6

    # 火星の公転の軌跡を描画
    line3=LineSegs()#1
    line3.setThickness(2)#2
    line3.setColor((0,0,0,1))#3
    r=15
    line3.moveTo(r,0,0)#4
    for a in range(10,360,10):
      # 円の描画
      x=math.cos(math.radians(a))
      y=math.sin(math.radians(a))
      line3.drawTo(r*x,r*y,0)#5
    line3.drawTo(r,0,0)#5
    cube3rot.attachNewNode(line3.create())#6

    # フォボスの公転の軌跡を描画
    line4=LineSegs()#1
    line4.setThickness(2)#2
    line4.setColor((0,0,0,1))#3
    r=3
    line4.moveTo(r,0,0)#4
    for a in range(10,360,10):
      # 円の描画
      x=math.cos(math.radians(a))
      y=math.sin(math.radians(a))
      line4.drawTo(r*x,r*y,0)#5
    line4.drawTo(r,0,0)#5
    cube4rot.attachNewNode(line4.create())#6

    # ダイモスの公転の軌跡を描画
    line5=LineSegs()#1
    line5.setThickness(2)#2
    line5.setColor((0,0,0,1))#3
    r=6
    line5.moveTo(r,0,0)#4
    for a in range(10,360,10):
      # 円の描画
      x=math.cos(math.radians(a))
      y=math.sin(math.radians(a))
      line5.drawTo(r*x,r*y,0)#5
    line5.drawTo(r,0,0)#5
    cube5rot.attachNewNode(line5.create())#6

  def exit(self):
    self.taskMgr.remove(self.taskMgr.getAllTasks())
    self.destroy()

app=CGProgram() # メインクラスの内容を実行
app.run()
