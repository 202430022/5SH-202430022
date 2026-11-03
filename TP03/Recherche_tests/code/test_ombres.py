"""Test isolé du shadow mapping (ombres dynamiques) de Panda3D.

Lance simplement :
    python test_ombres.py
La capture est écrite dans screenshots/05-ombres.png.
"""

from pathlib import Path

from panda3d.core import (
    AmbientLight,
    DirectionalLight,
    Filename,
    loadPrcFileData,
)

loadPrcFileData("", "win-size 960 540")
loadPrcFileData("", "window-title shadow-test")

from direct.showbase.ShowBase import ShowBase

app = ShowBase()
app.disableMouse()
app.setBackgroundColor(0.5, 0.7, 0.9, 1)

ground = app.loader.loadModel("models/box")
ground.reparentTo(app.render)
ground.setScale(40, 40, 0.05)
ground.setPos(-20, -20, -0.05)
ground.setTextureOff(1)
ground.setColor(0.6, 0.7, 0.6, 1)

caster = app.loader.loadModel("models/box")
caster.reparentTo(app.render)
caster.setPos(-1, -1, 0)
caster.setScale(2)
caster.setTextureOff(1)
caster.setColor(0.95, 0.85, 0.4, 1)

amb = AmbientLight("amb")
amb.setColor((0.5, 0.5, 0.5, 1))
app.render.setLight(app.render.attachNewNode(amb))

sun = DirectionalLight("sun")
sun.setColor((1, 1, 1, 1))
sun.setShadowCaster(True, 2048, 2048)
lens = sun.getLens()
lens.setFilmSize(12, 12)
lens.setNearFar(10, 45)
snp = app.render.attachNewNode(sun)
snp.setPos(10, 10, 20)
snp.lookAt(0, 0, 0)
app.render.setLight(snp)
app.render.setShaderAuto()

app.camera.setPos(0, -10, 5)
app.camera.lookAt(0, 0, 1)

state = {"n": 0}


def shot(task):
    state["n"] += 1
    if state["n"] < 30:
        return task.cont
    out = Path(__file__).resolve().parent / "screenshots" / "05-ombres.png"
    app.win.saveScreenshot(Filename.fromOsSpecific(str(out)))
    print("saved", out, "shadow caster", sun.isShadowCaster())
    app.userExit()
    return task.done


app.taskMgr.add(shot, "shot")
app.run()
