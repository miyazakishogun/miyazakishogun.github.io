import random
from panda3d.core import WindowProperties,DirectionalLight,AmbientLight
from direct.interval.IntervalGlobal import Sequence,Wait,Parallel,Func
from direct.gui.OnscreenText import OnscreenText,TextNode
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

    self.cam.setPos(2,-20,30)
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

    # 立方体の設定
    boxnum=6
    self.box=[]
    self.boxanim=[]
    for _ in range(0,boxnum):
      # 立方体の初期設定
      b=cube0.copyTo(self.render)
      b.setPos(0,0,0.5)
      self.box.append(b)

      # 立方体の平行移動・点滅・変色のアニメーションの初期設定
      self.boxanim.append(Wait(0))#7

      # 立方体の回転アニメーションの設定
      a=Sequence(b.hprInterval(10,(360,0,0)))

      # 立方体の回転アニメーションの実行
      a.loop()

    # 画面表示する文字の初期設定
    self.text1=OnscreenText(pos=(-1.3,0.9),scale=0.1,fg=(1,0.6,0,1),align=TextNode.ALeft)#1

    # 一定時間ごとに呼び出す関数を設定
    self.taskMgr.doMethodLater(0.033,self.timer1,'timer1')

  # 一定時間ごとに呼び出す関数
  def timer1(self,task):
    # すべての立方体のアニメーションが終了しているかの判定
    flag=True
    for a in self.boxanim:
      flag=flag and a.isStopped()#4
    
    # すべての立方体のアニメーションが終了している場合
    if flag:
      for i in range(0,len(self.box)):
        # 立方体のアニメーションの初期設定
        b=self.box[i]
        b.setColor((0,0,1,1))
        t=random.random()*4+1
        x=random.random()*16-8
        y=random.random()*16-8

        # 立方体の平行移動・点滅・変色のアニメーションの設定
        a=Parallel(#5
          Sequence(
          b.posInterval(t,(x,y,0.5),blendType='easeOut'),#8
          Func(b.hide),#6
          Wait(0.2),#7
          Func(b.show),#6
          Wait(0.2),#7
          Func(b.hide),#6
          Wait(0.2),#7
          Func(b.show),#6
          Wait(0.2)#7
          ),
          Sequence(
          b.colorInterval(t,(0,1,0,1))#9
          )
        )

        # 立方体の平行移動・点滅・変色のアニメーションの実行
        a.start()#10
        self.boxanim[i]=a
    # 画面表示する文字の設定
    text='Elapsed time: '+str(int(self.clock.getFrameTime()))#3
    self.text1.setText(text)#2

    # 一定時間が経過したら再びこの関数を呼び出すようにする
    return task.again

  def exit(self):
    self.taskMgr.remove(self.taskMgr.getAllTasks())
    self.destroy()

app=CGProgram() # メインクラスの内容を実行
app.run()
