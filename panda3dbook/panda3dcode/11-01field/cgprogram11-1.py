import math,random
from panda3d.core import WindowProperties,DirectionalLight,AmbientLight
from panda3d.core import CollisionNode,CollisionTraverser,CollisionRay,CollisionHandlerQueue,CollisionFloorMesh
from panda3d.core import GeomVertexData,GeomVertexFormat,GeomVertexWriter,GeomTriangles,Geom,GeomNode
from panda3d.core import NodePath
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

    sphere0=self.loader.loadModel('object/sphere.obj',noCache=True)

    # 衝突判定クラスの設定
    self.cTrav=CollisionTraverser()
    self.handler=CollisionHandlerQueue()#1

    # 地面の形状データの初期設定
    floorgvd=GeomVertexData('floorgvd',GeomVertexFormat.getV3n3(),Geom.UHDynamic)#2
    floorgvwv=GeomVertexWriter(floorgvd,'vertex')#3
    floorgvwn=GeomVertexWriter(floorgvd,'normal')#3
    floorgt=GeomTriangles(Geom.UHDynamic)#4

    #5 地面の衝突判定の初期設定
    floorcfm=CollisionFloorMesh()

    # 地面の大きさの初期設定
    rows=20
    cols=20
    self.length=20
    
    #19 地面の高さをランダムに設定
    height=[]
    for i in range(rows+1):
      height.append([])
      for j in range(cols+1):
        z=random.random()
        height[i].append(z)

    #20 地面の頂点データの設定
    vertex=[]
    for i in range(rows+1):
      vertex.append([])
      for j in range(cols+1):
        #20 頂点のx,y,z座標を保存
        y=i/rows*self.length-self.length/2
        x=j/cols*self.length-self.length/2
        z=height[i][j]
        floorgvwv.addData3(x,y,z)#6
        floorcfm.addVertex((x,y,z))#7
        vertex[i].append([x,y,z])
    
    #21 地面の法線データの設定
    for i in range(rows+1):
      for j in range(cols+1):
        #21 x方向の微分値pを計算する
        p=0
        n=0
        if j>=1:
          p+=vertex[i][j][2]-vertex[i][j-1][2]
          n+=1
        if j<=cols-1:
          p+=vertex[i][j+1][2]-vertex[i][j][2]
          n+=1
        p/=n

        #21 y方向の微分値qを計算する
        q=0
        n=0
        if i>=1:
          q+=vertex[i][j][2]-vertex[i-1][j][2]
          n+=1
        if i<=rows-1:
          q+=vertex[i+1][j][2]-vertex[i][j][2]
          n+=1
        q/=n

        #21 法線をpとqから計算して正規化して保存
        nx,ny,nz=-p,-q,1
        norm=math.sqrt(nx**2+ny**2+nz**2)
        nx/=norm
        ny/=norm
        nz/=norm
        floorgvwn.addData3(nx,ny,nz)#6
    
    #22 地面の面データの設定
    for i in range(rows):
      for j in range(cols):
        #22 四角形の3つの頂点の頂点番号を計算
        i00=i*(cols+1)+j
        i01=i*(cols+1)+(j+1)
        i11=(i+1)*(cols+1)+(j+1)
        i10=(i+1)*(cols+1)+j

        #22 四角形を2つに分割した2つの三角形の頂点番号を保存
        floorgt.addVertices(i00,i01,i11)#8
        floorgt.addVertices(i11,i10,i00)#8
        floorcfm.addTriangle(i00,i01,i11)#9
        floorcfm.addTriangle(i11,i10,i00)#9
    
    # 地面の形状データの設定
    floorg=Geom(floorgvd)#10
    floorg.addPrimitive(floorgt)#11
    floorgn=GeomNode('floorgn')#12
    floorgn.addGeom(floorg)#13

    # 地面の衝突判定の設定
    floorcn=CollisionNode('floor')
    floorcn.addSolid(floorcfm)#14

    # 地面の形状データと衝突判定の設定
    self.floor=NodePath('floor')
    self.floor.attachNewNode(floorgn)#15
    self.floor.attachNewNode(floorcn)#15
    self.floor.reparentTo(self.render)

    # プレイヤーの初期設定
    self.player=sphere0.copyTo(self.render)
    self.player.setPos(0,0,0.5)

    # プレイヤーの衝突判定の設定
    playercn=CollisionNode('player')
    playercn.addSolid(CollisionRay(0,0,0,0,0,-1))#16
    playercol=self.player.attachNewNode(playercn)
    self.cTrav.addCollider(playercol,self.handler)

    # カメラの設定
    self.cam.reparentTo(self.player)
    self.cam.setPos(-20,0,10)
    self.cam.lookAt(0,0,0)

    # プレイヤーのジャンプの初期設定
    self.jump=0

    #23 矢印キーで移動してSpaceキーでジャンプできるようにする
    self.keystate={
      'arrow_up':'up',
      'arrow_down':'up',
      'arrow_left':'up',
      'arrow_right':'up',
      'space':'up'}
    self.accept('arrow_up',self.keypress,['arrow_up','down'])
    self.accept('arrow_up-up',self.keypress,['arrow_up','up'])
    self.accept('arrow_down',self.keypress,['arrow_down','down'])
    self.accept('arrow_down-up',self.keypress,['arrow_down','up'])
    self.accept('arrow_left',self.keypress,['arrow_left','down'])
    self.accept('arrow_left-up',self.keypress,['arrow_left','up'])
    self.accept('arrow_right',self.keypress,['arrow_right','down'])
    self.accept('arrow_right-up',self.keypress,['arrow_right','up'])
    self.accept('space',self.keypress,['space','down'])
    self.accept('space-up',self.keypress,['space','up'])

    # 一定時間ごとに呼び出す関数を設定
    self.taskMgr.doMethodLater(0.033,self.timer1,'timer1')

  #23 キーを押した状態を保存
  def keypress(self,key,value):
    self.keystate[key]=value

  #24 地面の高さを計算
  def height(self,x,y,z):
    #24 プレイヤーをx,y,zに移動したときの半直線と地面の衝突判定を行う
    savex,savey,savez=self.player.getPos()
    self.player.setPos(x,y,z)
    self.cTrav.traverse(self.render)#17
    entry=self.handler.getEntries()#18
    self.player.setPos(savex,savey,savez)
    if entry:
      #24 衝突した点の高さを返す
      return min([e.getSurfacePoint(self.render).getZ() for e in entry])+0.5#18
    else:
      #24 地面がない場合
      return None

  # 一定時間ごとに呼び出す関数
  def timer1(self,task):
    # 地面の高さとプレイヤーの高さを比較してジャンプ中かどうかを判定する
    playerx,playery,playerz=self.player.getPos()
    floorz=self.height(playerx,playery,playerz)#25
    standing=True if playerz<=floorz else False#25

    #26 矢印キーを押した方向にプレイヤーを動かす
    if self.keystate['arrow_up']=='down':
      self.player.setPos(self.player,0.2,0,0)
    if self.keystate['arrow_down']=='down':
      self.player.setPos(self.player,-0.1,0,0)
    if self.keystate['arrow_left']=='down':
      self.player.setHpr(self.player,2,0,0)
    if self.keystate['arrow_right']=='down':
      self.player.setHpr(self.player,-2,0,0)
    
    #27 プレイヤーが地面の外に行かないようにする
    playerx,playery,playerz=self.player.getPos()
    if playery>=self.length/2-0.5: playery=self.length/2-0.5
    if playerx>=self.length/2-0.5: playerx=self.length/2-0.5
    if playery<=-self.length/2+0.5: playery=-self.length/2+0.5
    if playerx<=-self.length/2+0.5: playerx=-self.length/2+0.5

    #25 プレイヤーと地面との接触判定してめり込みの対応を行う
    floorz=self.height(playerx,playery,playerz)
    if standing:
      # ジャンプしていない場合はプレイヤーの高さを地面の高さに設定する
      playerz=floorz#25
      self.jump=0#28
    if self.keystate['space']=='down':#26
      if standing:#26
        # ジャンプしていない場合にSpaceキーを押した場合は上方向の速度を設定する
        self.jump=0.4#26
        standing=False#26
    if not standing:#28
      #28 ジャンプしている場合は下方向に加速する
      playerz+=self.jump
      self.jump-=0.02
    self.player.setPos(playerx,playery,playerz)

    # 一定時間が経過したら再びこの関数を呼び出すようにする
    return task.again

  def exit(self):
    self.taskMgr.remove(self.taskMgr.getAllTasks())
    self.destroy()

app=CGProgram() # メインクラスの内容を実行
app.run()
