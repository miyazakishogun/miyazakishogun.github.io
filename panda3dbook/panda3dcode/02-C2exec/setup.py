from setuptools import setup # ライブラリのインポート

# ファイルとライブラリの設定
setup(
  name='cgprogram',#1 プロジェクトの識別名
  options={
    'build_apps':{
      'gui_apps':{
        'cgprogram':'cgprogram2-5.py',#2 生成するアプリの指定
      },
      'log_filename':'output.log',
      'log_append':False,
      'include_patterns':[
        'object/*.obj',
        'object/*.mtl',
      ],
      'plugins':[
        'pandagl',
        'p3openal_audio',
        'p3assimp',
      ],
    }
  }
)
