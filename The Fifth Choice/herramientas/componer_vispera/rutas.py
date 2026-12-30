import os
AQUI=os.path.dirname(os.path.abspath(__file__))
GAME=G=os.path.join(AQUI,"..","..","game")+os.sep
RENDERS=os.environ.get("RENDERS",os.path.join(AQUI,"..","renders_crudos","a28"))+os.sep
SALIDA=os.environ.get("SALIDA",os.path.join(AQUI,"..","renders_crudos","a28","salida"))+os.sep
os.makedirs(SALIDA,exist_ok=True)
