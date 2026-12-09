import random # ライブラリのインポート
from panda3d.core import WindowProperties,DirectionalLight,AmbientLight
from panda3d.core import CollisionNode,CollisionSphere,CollisionBox,CollisionTraverser,CollisionHandlerPusher
from panda3d.core import Camera,NodePath,OrthographicLens
from direct.gui.OnscreenImage import OnscreenImage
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

    #1 正投影レンズの設定
    lens=OrthographicLens()
    lens.setFilmSize(2,2)
    lens.setNearFar(-1000,1000)

    #1 背景レイヤーの設定
    bgcam=Camera('background')
    bgcam.setLens(lens)
    bgnp=NodePath(bgcam)
    bgnp.setDepthTest(False)
    bgnp.setDepthWrite(False)
    bgdr=self.win.makeDisplayRegion()
    bgdr.setCamera(bgnp)

    #1 背景の奥行きの設定
    bgdr.sort=-100

    #1 前景レイヤーの設定
    fgcam=Camera('foreground')
    fgcam.setLens(lens)
    fgnp=NodePath(fgcam)
    fgnp.setDepthTest(False)
    fgnp.setDepthWrite(False)
    fgdr=self.win.makeDisplayRegion()
    fgdr.setCamera(fgnp)

    #1 前景の奥行きの設定
    fgdr.sort=100

    #1 背景画像の読み込み
    background=OnscreenImage('image/background.jpg',scale=(1,1,1))
    background.reparentTo(bgnp)

    # ゲーム開始画像の読み込み
    self.foreground1=OnscreenImage('image/gamestart.png',scale=(0.66,1,1))#1
    self.foreground1.reparentTo(fgnp)#1
    self.foreground1.setTransparency(True)#2

    #3 ゲーム開始画像を非表示
    self.foreground1.hide()

    # ゲーム終了画像の読み込み
    self.foreground2=OnscreenImage('image/gameover.png',scale=(0.66,1,1))#1
    self.foreground2.reparentTo(fgnp)#1
    self.foreground2.setTransparency(True)#2

    #3 ゲーム終了画像を非表示
    self.foreground2.hide()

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
    floor.setScale(16,16,0.2)
    floor.setPos(0,0,-0.1)

    # 衝突判定クラスの設定
    self.cTrav=CollisionTraverser()
    handler=CollisionHandlerPusher()
    handler.addInPattern('collision-%fn')#4

    # プレイヤーの初期設定
    self.player=sphere0.copyTo(self.render)
    self.player.setPos(0.5,0.5,0.5)

    # プレイヤーの衝突判定の設定
    playercn=CollisionNode('player')
    playercn.addSolid(CollisionSphere(0,0,0,0.4))
    playercol=self.player.attachNewNode(playercn)
    self.cTrav.addCollider(playercol,handler)#6
    handler.addCollider(playercol,self.player)#6
    self.accept('collision-player',self.collide)#5

    # アイテムの初期設定
    self.treasure=sphere0.copyTo(self.render)
    self.treasure.setPos(1.5,1.5,0.5)

    # アイテムの衝突判定の設定
    treasurecn=CollisionNode('treasure')
    treasurecn.addSolid(CollisionSphere(0,0,0,0.4))
    self.treasurecol=self.treasure.attachNewNode(treasurecn)

    # 敵の初期設定
    self.enemy=sphere0.copyTo(self.render)
    self.enemy.setPos(-4.5,6.5,0.5)

    # 敵の衝突判定の設定
    enemycn=CollisionNode('enemy')
    enemycn.addSolid(CollisionSphere(0,0,0,0.4))
    enemycol=self.enemy.attachNewNode(enemycn)
    self.cTrav.addCollider(enemycol,handler)#6
    handler.addCollider(enemycol,self.enemy)#6

    #7 敵の動きの設定
    self.enemydir=0
    self.enemydirlist=[[0.1,0,0],[0,0.1,0],[-0.1,0,0],[0,-0.1,0]]

    # ステージの設定
    wall=[
      [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
      [1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1],
      [1,0,1,1,1,1,1,0,1,0,1,1,0,1,1,1],
      [1,0,1,0,1,0,0,0,1,0,1,0,0,0,1,1],
      [1,0,1,0,1,0,1,0,0,0,0,0,1,0,0,1],
      [1,0,0,0,1,0,1,1,1,0,1,1,1,1,0,1],
      [1,0,1,0,1,0,0,0,0,0,1,1,0,1,1,1],
      [1,0,1,0,1,1,0,1,0,1,1,0,0,0,0,1],
      [1,0,1,0,0,0,0,1,0,0,1,1,1,1,0,1],
      [1,0,1,1,0,1,0,1,1,0,1,1,0,0,0,1],
      [1,0,0,0,0,1,0,0,0,0,0,1,0,1,1,1],
      [1,0,1,0,1,1,0,1,0,1,0,0,0,0,0,1],
      [1,0,1,0,0,0,0,1,0,1,1,1,1,1,0,1],
      [1,0,1,1,0,1,0,0,0,0,0,1,0,1,1,1],
      [1,0,0,0,0,1,0,1,0,1,0,0,0,0,0,1],
      [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
    ]

    # 壁の衝突判定の設定
    cnodebox=CollisionNode('wall')
    cnodebox.addSolid(CollisionBox((0,0,0),0.5,0.5,0.5))
    for i in range(0,16):
      for j in range(0,16):
        if wall[i][j]==1:
          # 壁の初期設定
          wall1=cube0.copyTo(self.render)
          wall1.setPos(j-7.5,-(i-7.5),0.5)

          # 壁の衝突判定の設定
          wall1.attachNewNode(cnodebox)

    #3 ゲーム開始画像の表示
    self.foreground1.show()

    #8 Spaceキーを押したらゲームスタート
    self.accept('space',self.startgame)

  # ゲーム開始
  def startgame(self):
    #9 Spaceキーを押しても何もしない
    self.ignore('space')

    #3 ゲーム開始画像の非表示
    self.foreground1.hide()

    # 矢印キーでプレイヤーを操作できるようにする
    self.accept('arrow_up',self.keyup)
    self.accept('arrow_up-repeat',self.keyup)
    self.accept('arrow_down',self.keydown)
    self.accept('arrow_down-repeat',self.keydown)
    self.accept('arrow_left',self.keyleft)
    self.accept('arrow_left-repeat',self.keyleft)
    self.accept('arrow_right',self.keyright)
    self.accept('arrow_right-repeat',self.keyright)

    #10 敵を動かすための関数を呼び出す時間間隔を設定
    self.taskMgr.doMethodLater(0.033,self.timer1,'timer1')

  # ゲーム終了
  def finishgame(self):
    #9 矢印キーを押しても何もしない
    self.ignore('arrow_up')
    self.ignore('arrow_up-repeat')
    self.ignore('arrow_down')
    self.ignore('arrow_down-repeat')
    self.ignore('arrow_left')
    self.ignore('arrow_left-repeat')
    self.ignore('arrow_right')
    self.ignore('arrow_right-repeat')

    #11 敵を動かさないようにする
    self.taskMgr.remove('timer1')

    #3 ゲーム終了画像の表示
    self.foreground2.show()

  # 接触したときの処理
  def collide(self,entry):
    #13 接触した二つの物体を取得
    hit=[entry.getFromNodePath().getName(),entry.getIntoNodePath().getName()]

    #13 プレイヤーとアイテムが接触した場合
    if 'player' in hit and 'treasure' in hit:
      #14 アイテムを消去する
      self.treasure.removeNode()
    
    #13 プレイヤーと敵が接触した場合
    if 'player' in hit and 'enemy' in hit:
      # ゲームを終了する
      self.finishgame()

  # 一定時間ごとに呼び出す関数
  def timer1(self,task):
    #7 敵の向きをランダムに変える
    if random.randint(0,9)==0:
      self.enemydir=random.randint(0,3)

    #7 敵を移動させる
    x,y,z=self.enemy.getPos()
    vx,vy,vz=self.enemydirlist[self.enemydir]
    self.enemy.setPos(x+vx,y+vy,z+vz)

    #12 一定時間が経過したら再びこの関数を呼び出すようにする
    return task.again

  # キーを押したらプレイヤーを動かす
  def keyup(self):
    x,y,z=self.player.getPos()
    self.player.setPos(x,y+0.25,z)
  def keydown(self):
    x,y,z=self.player.getPos()
    self.player.setPos(x,y-0.25,z)
  def keyleft(self):
    x,y,z=self.player.getPos()
    self.player.setPos(x-0.25,y,z)
  def keyright(self):
    x,y,z=self.player.getPos()
    self.player.setPos(x+0.25,y,z)

  def exit(self):
    self.taskMgr.remove(self.taskMgr.getAllTasks())
    self.destroy()

app=CGProgram() # メインクラスの内容を実行
app.run()
