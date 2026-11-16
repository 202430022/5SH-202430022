"""
TP03 - Évaluation de Panda3D
Échantillon de test : scène 3D, caméra orbitale, éclairage, animation,
HUD, test de charge et captures d'écran.

Exécution :
    python main.py                 # démo interactive
    python main.py --shot          # génère les captures puis quitte
    python main.py --benchmark     # mesure les FPS puis quitte
    python main.py --pbr           # active le rendu PBR (panda3d-simplepbr)

Commandes :
    Flèches / ZQSD  orbiter la caméra
    Molette         zoom
    C               ajouter / retirer 500 cubes
    F3              fil de fer
    L               jour / nuit
    F12             capture d'écran
    Échap           quitter
"""

import math
import sys
import time
from pathlib import Path

from panda3d.core import (
    AmbientLight,
    AntialiasAttrib,
    CardMaker,
    DirectionalLight,
    Filename,
    Fog,
    KeyboardButton,
    TextNode,
    TextureStage,
    loadPrcFileData,
)

# ---------------------------------------------------------------------------
# Configuration du moteur (doit être faite avant ShowBase)
# ---------------------------------------------------------------------------
BENCHMARK = "--benchmark" in sys.argv
SHOT_MODE = "--shot" in sys.argv
USE_PBR = "--pbr" in sys.argv
NO_CUBES = "--no-cubes" in sys.argv

loadPrcFileData("", "win-size 1280 720")
loadPrcFileData("", "window-title Panda3D - TP03 - Alix VIGNY")
loadPrcFileData("", "sync-video false" if BENCHMARK else "sync-video true")
loadPrcFileData("", "framebuffer-srgb true")
if BENCHMARK:
    # Pas de son pendant la mesure de performance.
    loadPrcFileData("", "audio-library-name null")

from direct.actor.Actor import Actor  # noqa: E402
from direct.gui.OnscreenText import OnscreenText  # noqa: E402
from direct.showbase.ShowBase import ShowBase  # noqa: E402


class TP03Demo(ShowBase):
    def __init__(self) -> None:
        super().__init__()

        self.disableMouse()
        self.camLens.setFov(55)
        self.setBackgroundColor(0.45, 0.62, 0.78, 1)

        if USE_PBR:
            try:
                import simplepbr

                simplepbr.init(enable_shadows=True)
                print("[TP03] PBR activé via panda3d-simplepbr")
            except Exception as exc:  # pragma: no cover - dépend de l'installation
                print(f"[TP03] PBR indisponible, rendu standard : {exc}")

        self.cubes: list = []
        self.spin_angle = 0.0
        self.night = False
        self.wireframe = False
        self.orbit_yaw = 20.0
        self.orbit_pitch = 6.0
        self.orbit_distance = 14.0
        self.target_z = 1.5
        self.frame_times: list[float] = []
        self.shot_stage = 0
        self.shot_frames = 0

        self._build_scene()
        self._build_lighting()
        self._build_hud()
        self._bind_keys()
        self._update_camera()

        self.taskMgr.add(self._spin_task, "spin-cubes")
        self.taskMgr.add(self._camera_task, "orbit-camera")
        self.taskMgr.add(self._hud_task, "hud")

        if SHOT_MODE:
            self.taskMgr.add(self._shot_task, "screenshots")
        elif BENCHMARK:
            self.taskMgr.add(self._benchmark_task, "benchmark")

    # ------------------------------------------------------------------
    # Construction de la scène
    # ------------------------------------------------------------------
    def _build_scene(self) -> None:
        # Sol texturé : une simple carte XY, beaucoup plus léger que le modèle
        # "environment" fourni avec Panda3D (forêt de bambous).
        ground = CardMaker("ground")
        ground.setFrame(-50, 50, -50, 50)
        self.ground = self.render.attachNewNode(ground.generate())
        self.ground.setP(-90)  # CardMaker génère une carte verticale : on la couche.
        self.ground.setTwoSided(True)
        self.ground.setDepthOffset(1)
        self.ground.setTexture(self.loader.loadTexture("models/maps/envir-ground.jpg"))
        self.ground.setTexScale(TextureStage.getDefault(), 20, 20)
        self.ground.setColorScale(0.8, 0.9, 0.8, 1)

        self.fog = Fog("fog")
        self.fog.setColor(0.45, 0.62, 0.78)
        self.fog.setLinearRange(18, 55)
        self.render.setFog(self.fog)

        self.panda = Actor("models/panda-model", {"walk": "models/panda-walk4"})
        self.panda.reparentTo(self.render)
        self.panda.setScale(0.0045)
        self.panda.setPos(0, 0, 0)
        self.panda.loop("walk")

        self.box = self.loader.loadModel("models/box")
        self.box.setScale(0.35)

        self.render.setAntialias(AntialiasAttrib.MMultisample)

        # Un repère visuel pour montrer que la scène est bien en 3D.
        self.marker = self.loader.loadModel("models/teapot")
        self.marker.reparentTo(self.render)
        self.marker.setScale(0.35)
        self.marker.setPos(4, -2, 0)
        self.marker.setColorScale(0.9, 0.75, 0.2, 1)

        if not BENCHMARK:
            try:
                self.click = self.loader.loadSfx("models/audio/sfx/GUI_click.wav")
            except Exception:
                self.click = None
        else:
            self.click = None

    def _build_lighting(self) -> None:
        self.ambient = AmbientLight("ambient")
        self.ambient.setColor((0.45, 0.45, 0.5, 1))
        self.ambient_np = self.render.attachNewNode(self.ambient)
        self.render.setLight(self.ambient_np)

        self.sun = DirectionalLight("sun")
        self.sun.setColor((0.9, 0.85, 0.75, 1))
        self.sun_np = self.render.attachNewNode(self.sun)
        self.sun_np.setPos(15, 15, 30)
        self.sun_np.lookAt(0, 0, 0)
        self.render.setLight(self.sun_np)

        # Le shadow mapping est testé séparément (test_ombres.py) : sur une
        # grande carte, il demande un réglage fin du frustum pour éviter l'acné.
        self.render.setShaderAuto()

    def _build_hud(self) -> None:
        common = dict(
            scale=0.045,
            fg=(1, 1, 1, 1),
            shadow=(0, 0, 0, 0.7),
            mayChange=True,
        )
        self.hud = OnscreenText(
            text="", pos=(-1.3, 0.9), align=TextNode.ALeft, **common
        )
        self.help = OnscreenText(
            text=(
                "Flèches / ZQSD : orbiter   Molette : zoom   "
                "C : 500 cubes   F3 : fil de fer   L : jour/nuit   F12 : capture   Échap : quitter"
            ),
            pos=(-1.3, -0.92),
            align=TextNode.ALeft,
            scale=0.038,
            fg=(1, 1, 1, 1),
            shadow=(0, 0, 0, 0.7),
        )
        self.title = OnscreenText(
            text="Panda3D 1.10.16 - TP03",
            pos=(1.3, 0.9),
            align=TextNode.ARight,
            scale=0.05,
            fg=(1, 1, 1, 1),
            shadow=(0, 0, 0, 0.7),
        )

    def _bind_keys(self) -> None:
        self.accept("escape", self.userExit)
        self.accept("f3", self.toggle_wireframe)
        self.accept("l", self.toggle_night)
        self.accept("c", self.toggle_cubes)
        self.accept("f12", self.save_screenshot)
        self.accept("wheel_up", self.zoom_in)
        self.accept("wheel_down", self.zoom_out)

    # ------------------------------------------------------------------
    # Contrôles
    # ------------------------------------------------------------------
    def _camera_task(self, task):
        mouse = self.mouseWatcherNode
        if mouse.is_button_down(KeyboardButton.left()):
            self.orbit_yaw -= 55 * self.clock.getDt()
        if mouse.is_button_down(KeyboardButton.right()):
            self.orbit_yaw += 55 * self.clock.getDt()
        if mouse.is_button_down(KeyboardButton.up()):
            self.orbit_pitch = min(80, self.orbit_pitch + 40 * self.clock.getDt())
        if mouse.is_button_down(KeyboardButton.down()):
            self.orbit_pitch = max(-80, self.orbit_pitch - 40 * self.clock.getDt())
        self._update_camera()
        return task.cont

    def _update_camera(self) -> None:
        yaw = math.radians(self.orbit_yaw)
        pitch = math.radians(self.orbit_pitch)
        x = self.orbit_distance * math.cos(pitch) * math.sin(yaw)
        y = -self.orbit_distance * math.cos(pitch) * math.cos(yaw)
        z = self.target_z + self.orbit_distance * math.sin(pitch)
        self.camera.setPos(x, y, z)
        self.camera.lookAt(0, 0, self.target_z)

    def zoom_in(self) -> None:
        self.orbit_distance = max(5.0, self.orbit_distance - 1.0)
        self._update_camera()

    def zoom_out(self) -> None:
        self.orbit_distance = min(40.0, self.orbit_distance + 1.0)
        self._update_camera()

    def toggle_wireframe(self) -> None:
        self.wireframe = not self.wireframe
        if self.wireframe:
            self.render.setRenderModeWireframe()
        else:
            self.render.clearRenderMode()

    def toggle_night(self) -> None:
        self.night = not self.night
        if self.night:
            self.setBackgroundColor(0.02, 0.03, 0.08, 1)
            self.fog.setColor(0.02, 0.03, 0.08)
            self.sun.setColor((0.25, 0.3, 0.55, 1))
            self.ambient.setColor((0.12, 0.13, 0.2, 1))
        else:
            self.setBackgroundColor(0.45, 0.62, 0.78, 1)
            self.fog.setColor(0.45, 0.62, 0.78)
            self.sun.setColor((0.9, 0.85, 0.75, 1))
            self.ambient.setColor((0.45, 0.45, 0.5, 1))

    def toggle_cubes(self) -> None:
        if self.cubes:
            for cube in self.cubes:
                cube.removeNode()
            self.cubes.clear()
        else:
            # Mur de 25 x 20 = 500 cubes derrière le panda.
            for i in range(5000):
                col = i % 25
                row = i // 25
                cube = self.box.copyTo(self.render)
                cube.setPos(-5 + col * 0.4, 7.0, row * 0.35)
                cube.setScale(0.28)
                cube.setTextureOff(1)
                cube.setColorScale(
                    0.2 + col / 25 * 0.7,
                    0.3 + row / 20 * 0.6,
                    0.9 - row / 20 * 0.6,
                    1,
                )
                self.cubes.append(cube)
        if self.click is not None:
            self.click.play()

    def _spin_task(self, task):
        self.spin_angle = (self.spin_angle + 35 * self.clock.getDt()) % 360
        for cube in self.cubes:
            cube.setHpr(self.spin_angle, 0, self.spin_angle * 0.3)
        return task.cont

    # ------------------------------------------------------------------
    # HUD
    # ------------------------------------------------------------------
    def _hud_task(self, task):
        fps = self.clock.getAverageFrameRate()
        frame_ms = 1000.0 / fps if fps > 0 else 0.0
        self.hud.setText(
            f"FPS : {fps:5.1f}   ({frame_ms:4.1f} ms)\n"
            f"Objets animés : {len(self.cubes)}\n"
            f"Mode : {'nuit' if self.night else 'jour'}"
            f"{'   fil de fer' if self.wireframe else ''}"
            f"{'   PBR' if USE_PBR else ''}"
        )
        return task.cont

    # ------------------------------------------------------------------
    # Captures et benchmark
    # ------------------------------------------------------------------
    def save_screenshot(self) -> None:
        out = Path(__file__).resolve().parent / "screenshots"
        out.mkdir(exist_ok=True)
        name = f"capture-{time.strftime('%Y%m%d-%H%M%S')}.png"
        path = out / name
        self.win.saveScreenshot(Filename.fromOsSpecific(str(path)))
        print(f"[TP03] capture : {path}")

    def _shot_task(self, task):
        self.shot_frames += 1
        if self.shot_frames < 20:
            return task.cont

        out = Path(__file__).resolve().parent / "screenshots"
        out.mkdir(exist_ok=True)

        if self.shot_stage == 0:
            self.win.saveScreenshot(
                Filename.fromOsSpecific(str(out / "01-scene.png"))
            )
            self.toggle_cubes()
            self.shot_stage = 1
            self.shot_frames = 0
            return task.cont

        if self.shot_stage == 1:
            self.win.saveScreenshot(
                Filename.fromOsSpecific(str(out / "02-500-cubes.png"))
            )
            self.toggle_night()
            self.shot_stage = 2
            self.shot_frames = 0
            return task.cont

        if self.shot_stage == 2:
            self.win.saveScreenshot(
                Filename.fromOsSpecific(str(out / "03-nuit.png"))
            )
            self.toggle_night()
            self.toggle_wireframe()
            self.shot_stage = 3
            self.shot_frames = 0
            return task.cont

        self.win.saveScreenshot(
            Filename.fromOsSpecific(str(out / "04-fil-de-fer.png"))
        )
        print("[TP03] captures générées dans", out)
        self.userExit()
        return task.done

    def _benchmark_task(self, task):
        self.frame_times.append(self.clock.getDt())
        if len(self.frame_times) == 1 and not NO_CUBES:
            self.toggle_cubes()  # 500 cubes

        if len(self.frame_times) < 300:
            return task.cont

        values = self.frame_times[5:]  # on ignore l'échauffement
        avg = sum(values) / len(values)
        ordered = sorted(values)
        p99 = ordered[int(len(ordered) * 0.99) - 1]
        print(
            "[TP03] BENCHMARK "
            f"frames={len(values)} "
            f"avg_fps={1.0 / avg:.1f} "
            f"avg_ms={avg * 1000:.2f} "
            f"min_ms={min(values) * 1000:.2f} "
            f"max_ms={max(values) * 1000:.2f} "
            f"p99_ms={p99 * 1000:.2f} "
            f"objets={len(self.cubes)}"
        )
        self.userExit()
        return task.done


def main() -> None:
    app = TP03Demo()
    app.run()


if __name__ == "__main__":
    main()
