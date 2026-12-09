import csv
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

    self.cam.setPos(1,-10,15)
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

    stone0=self.loader.loadModel('object/stone.obj',noCache=True)

    floor=cube0.copyTo(self.render)
    floor.setScale(8,8,0.2)
    floor.setPos(0,0,-0.1)

    #1 石の配置
    self.stone=[[None]*8 for _ in range(8)]
    for i in range(0,8):
      for j in range(0,8):
        #1 石の初期設定
        self.stone[i][j]=stone0.copyTo(self.render)
        self.stone[i][j].setPos(j-3.5,-(i-3.5),0.1)

        #1 石を非表示
        self.stone[i][j].hide()

    # 対戦ファイルを読み込み
    self.turn=0#2
    self.match=[]#3
    while True:
      try:#4
        board=[]#5
        with open('othello/board%02d.csv'%self.turn,newline='') as f:#4
          #4 ファイルの読み込み
          reader=csv.reader(f)
          for row in reader:
            # 読み込んだ一行分のデータを保存
            board.append([int(s) for s in row])#4#5
        # 次の盤面を読み込むための変数を設定
        self.turn+=1#2

        # 読み込んだ盤面全体を保存
        self.match.append(board)#3#5
      except:#4
        # ファイルが存在しなくなったら終了
        break
    self.turn=0#2
    
    # 一定時間ごとに呼び出す関数を設定
    self.taskMgr.doMethodLater(0.5,self.timer1,'timer1')

  # 一定時間ごとに呼び出す関数
  def timer1(self,task):
    if self.turn==len(self.match):
      #6 最終局面まで到達したら終了
      return task.done
    # 次の盤面情報を読み込む
    board=self.match[self.turn]#5
    self.turn+=1#2

    # 盤面を表示
    for i in range(0,8):
      for j in range(0,8):
        if board[i][j]!=0:#5
          # 石を表示する
          self.stone[i][j].show()#7
        if board[i][j]==1:#5
          # 石を0°の向きにする（白の面を上にする）
          self.stone[i][j].setHpr(0,0,0)#8
        if board[i][j]==-1:#5
          # 石を180°の向きにする（黒の面を上にする）
          self.stone[i][j].setHpr(0,0,180)#9
    # 一定時間が経過したら再びこの関数を呼び出すようにする
    return task.again

  def exit(self):
    self.taskMgr.remove(self.taskMgr.getAllTasks())
    self.destroy()

app=CGProgram() # メインクラスの内容を実行
app.run()
