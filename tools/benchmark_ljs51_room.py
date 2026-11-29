"""Score three fixed photographic views of the same live 3D room.

Supply the original Figure 5 crop, the Saxon Academy's 640 px image, and
the native middle JPEG (xref 154, PDF page 17) from Awad's Figure 21.
Reference photographs stay on the evaluation machine. The viewer receives
only the camera pose. Output includes both renderings and regional scores.
"""

import argparse
import hashlib
import json
from pathlib import Path
import time
import sys
import subprocess
from urllib.request import urlopen

import cv2
import numpy as np
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
from skimage.metrics import structural_similarity
from ljs51_room_survey import draw_registration, register, reprojection
from library_command_post_state import run_progress


VIEWS = {
    "figure5": {
        "label": "Figure 5, 1899",
        "source": "https://www.opendata.uni-halle.de/bitstream/1981185920/110586/1/BTS_140_Damascus_Fragments.pdf",
        "sha256": "4cbed2c7bea8cf709e370fca4a676d258a4b98f782a9f72b5e9a45b2edfb4634",
        "size": (1046, 756),
        "regions": {
            "front": (375, 125, 832, 485),
            "end": (849, 15, 1040, 590),
            "niche": (15, 62, 245, 548),
            "plinth": (350, 520, 1040, 745),
        },
    },
    "saxon": {
        "label": "Saxon Academy / Oppenheim archive",
        "source": "https://www.saw-leipzig.de/de/forschung/projekte/bibliotheca-arabica",
        "sha256": "6b0377b02e784d57d8a5a5872e732b359e47391b20e6563719098f2a9f0cc6f3",
        "size": (640, 463),
        "regions": {
            "near cabinet": (0, 0, 201, 454),
            "far cabinet and arch": (203, 101, 307, 379),
            "striped window and cushions": (313, 74, 419, 405),
            "prayer niche and globes": (421, 69, 632, 429),
        },
        # Cabinet mouldings and the receding wall courses set the two
        # vanishing points. Two heights on the island corner set the distance.
        # Panel 21B resolves the island's width and fixes this corner's
        # position relative to the arched cupboard and mihrab. The middle
        # crossbar, withheld from the fit, reprojects within 4 px vertically.
        "pose": {
            "position": [31.585063, 4.284184, -6.316863],
            "forward": [-0.167979, 0.104201, -0.980268],
            "up": [0.027198, 0.994509, 0.101054],
            "fov": 50.035291,
        },
    },
    "figure21b": {
        "label": "Awad, Figure 21B",
        "source": "https://ejournal.uin-malang.ac.id/index.php/JIA/article/download/28801/pdf#page=17",
        "sha256": "7a687bd5a861258114946b778912fd9de988575609ad24bc62ffcdbd30d61869",
        "size": (216, 138),
        # The embedded photograph has a narrow white mount. Keep every
        # native pixel for registration; score inside all four paper edges.
        "frame": (10, 9, 206, 127),
        "regions": {
            "arched cupboard": (15, 49, 62, 111),
            "long cabinet side": (65, 48, 99, 119),
            "cabinet end and feet": (98, 39, 171, 127),
            "crest and upper wall": (65, 9, 172, 46),
        },
        # Fit to the arch, cupboard uprights, front corner and distant
        # corner of the island. The far edge of the cabinet end is withheld
        # so its width remains an independent check on the 3D geometry.
        "pose": {
            "position": [16.689785, 5.129003, 13.569407],
            "forward": [-0.102351, 0.113019, -0.988307],
            "up": [0.044022, 0.993066, 0.109004],
            "fov": 46.173834,
        },
    },
}


def score_view(reference, render, regions, frame=None):
    if reference.shape != render.shape:
        raise ValueError(f"Image sizes differ: {reference.shape} and {render.shape}")
    height, width = reference.shape
    scores = {}
    for name, (left, top, right, bottom) in {"full": frame or (0, 0, width, height), **regions}.items():
        a = reference[top:bottom, left:right]
        b = render[top:bottom, left:right]
        scales = []
        for scale in (1, 2, 4, 8):
            kwargs = dict(fx=1 / scale, fy=1 / scale, interpolation=cv2.INTER_AREA)
            small_a = cv2.resize(a, None, **kwargs)
            small_b = cv2.resize(b, None, **kwargs)
            side = min(7, *small_a.shape)
            # Panel B is only 216 x 138. Its smallest regional reductions
            # use a 3- or 5-pixel SSIM window at their native sampling.
            window = side if side % 2 else side - 1
            scales.append(structural_similarity(small_a, small_b, win_size=window, data_range=255))
        scores[name] = round(100 * float(np.mean(scales)), 2)
    # Retain the original benchmark's regional rounding and weights.
    combined = 0.5 * scores["full"] + sum(scores[name] for name in regions) * 0.125
    return {"score": round(combined, 2), "regions": scores}


def capture(page, url, view, output):
    width, height = view["size"]
    page.set_viewport_size({"width": width, "height": height})
    target_url = url.rstrip("/") + "/?open=4&view=figure5"
    # All reference cameras inspect the same stationary scene. Retain its
    # geometry, decoded textures, shadow maps and reflection captures.
    if page.url != target_url:
        page.goto(target_url)
    page.wait_for_function("!!window.__b?.roomReady")
    dimensions = page.evaluate("() => window.__b.roomReady")
    # At panel B's native width the bottom toolbar can extend offscreen.
    # Invoke the viewer's existing reset handler without moving the viewport.
    page.locator("#reset").evaluate("button => button.click()")
    if "pose" not in view:
        camera = page.evaluate("""() => {
          const {camera, controls, roomOffset} = window.__b;
          return [...camera.position.clone().sub(roomOffset).toArray(),
                  ...controls.target.clone().sub(roomOffset).toArray(), camera.fov,
                  camera.view.offsetX, camera.view.offsetY];
        }""")
        expected = [7.1, 3.75, 3.2, 7.1, 3.75, -20.4,
                    np.degrees(2*np.arctan(378/860)), -.63, -37.17]
        if not np.allclose(camera, expected, atol=1e-5, rtol=0):
            raise RuntimeError(f"The original Figure 5 camera has moved: {camera}")
    if "pose" in view:
        page.evaluate("""pose => {
          const {camera, controls} = window.__b;
          camera.clearViewOffset();
          camera.fov = pose.fov;
          camera.up.fromArray(pose.up).normalize();
          camera.position.fromArray(pose.position).add(window.__b.roomOffset);
          controls.maxPolarAngle = Math.PI;
          controls.target.fromArray(pose.forward).multiplyScalar(12).add(camera.position);
          camera.updateProjectionMatrix();
          controls.update();
        }""", view["pose"])
    page.add_style_tag(content="header,#bar{visibility:hidden}")
    page.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")
    page.screenshot(path=output)
    requests = page.evaluate("performance.getEntriesByType('resource').map(entry => entry.name)")
    archival_files = {"case-front.jpg", "case-end.jpg", "figure5-color.jpg", "niche-wall.jpg",
                      "runner.jpg", "frieze.jpg", "weave.jpg", "ljs-saxon-reference.jpg"}
    for request in requests:
        if request.split("?")[0].rsplit("/", 1)[-1] in archival_files:
            raise RuntimeError(f"Viewer requested a photographic reference: {request}")
    return dimensions


def comparison(reference_path, render_path, output, name):
    with Image.open(reference_path) as original, Image.open(render_path) as render:
        width, height = original.size
        sheet = Image.new("RGB", (2 * width + 8, height + 34), "#211e1a")
        draw = ImageDraw.Draw(sheet)
        for x, label, frame in [(0, name, original), (width + 8, "3D reconstruction", render)]:
            draw.text((x + 9, 8), label, fill="#f5f1e9", font_size=15)
            sheet.paste(frame.convert("RGB"), (x, 34))
        sheet.save(output, quality=92)


def scene_fingerprint():
    root = Path(__file__).resolve().parents[1] / "docs" / "ljs51-book"
    digest = hashlib.sha256(Path(__file__).read_bytes())
    for path in sorted(root.rglob("*")):
        if path.is_file():
            digest.update(str(path.relative_to(root)).encode())
            with path.open("rb") as stream:
                for block in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(block)
    return digest.hexdigest()


def verify_served_sources(url):
    root = Path(__file__).resolve().parents[1] / "docs" / "ljs51-book"
    for name in ("book.js", "library.js"):
        with urlopen(url.rstrip("/") + "/" + name, timeout=15) as response:
            served = response.read()
        if served != (root / name).read_bytes():
            raise RuntimeError(f"Cannot reuse captures: served {name} differs from the working copy")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in VIEWS:
        parser.add_argument("--" + name, required=True, type=Path)
    parser.add_argument("--url", default="http://127.0.0.1:8751")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--plan", type=Path, help="Original Syrie médiévale illustration 1 for overlay")
    parser.add_argument("--views", nargs="+", choices=VIEWS, default=list(VIEWS),
                        help="Render selected views for a targeted comparison")
    parser.add_argument("--reuse", action="store_true",
                        help="Reuse captures only when their image hashes and complete viewer fingerprint match")
    args = parser.parse_args()
    started = time.monotonic()
    selected = {name: VIEWS[name] for name in dict.fromkeys(args.views)}
    completed = []
    run_progress("started", "Full benchmark started" if len(selected)==3 else "Targeted check started",
                 views=list(selected), completed=completed,
                 output_dir=str(args.output.resolve()),
                 command="python " + subprocess.list2cmdline(sys.argv))
    references = {}
    for name, view in VIEWS.items():
        path = getattr(args, name)
        if hashlib.sha256(path.read_bytes()).hexdigest() != view["sha256"]:
            parser.error(f"{path} differs from the registered {name} photograph")
        references[name] = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
    args.output.mkdir(parents=True, exist_ok=True)
    fingerprint = scene_fingerprint()
    cache_path = args.output / "captures.json"
    cache = json.loads(cache_path.read_text()) if cache_path.exists() else {}
    if cache.get("fingerprint") != fingerprint:
        cache = {"fingerprint": fingerprint, "captures": {}}
    if args.reuse and cache["captures"]:
        verify_served_sources(args.url)
    scores = {}
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="msedge",
            args=["--enable-unsafe-swiftshader", "--use-angle=swiftshader"])
        page = browser.new_page(device_scale_factor=1)
        page.set_default_timeout(90000)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
        page.route("**/favicon.ico", lambda route: route.fulfill(status=204))
        for name, view in selected.items():
            output = args.output / (name + ".jpg")
            run_progress("rendering", "Checking " + view["label"], views=list(selected),
                         completed=completed, view=name, elapsed_seconds=time.monotonic()-started)
            previous = cache["captures"].get(name, {})
            reuse = (args.reuse and previous.get("url") == args.url and output.exists()
                     and previous.get("browser") == browser.version
                     and previous.get("image_hash") == hashlib.sha256(output.read_bytes()).hexdigest())
            if reuse:
                dimensions = previous["dimensions"]
                print(name, "reused unchanged capture", flush=True)
            else:
                dimensions = capture(page, args.url, view, output)
                if errors:
                    raise RuntimeError(errors)
                cache["captures"][name] = {
                    "url": args.url, "dimensions": dimensions,
                    "browser": browser.version,
                    "image_hash": hashlib.sha256(output.read_bytes()).hexdigest(),
                }
                cache_path.write_text(json.dumps(cache, indent=2) + "\n")
            scores[name] = score_view(references[name], cv2.imread(str(output), 0), view["regions"],
                                      view.get("frame"))
            comparison(getattr(args, name), output, args.output / (name + "-comparison.jpg"),
                       view["label"])
            print(name, scores[name], flush=True)
            completed.append(name)
            run_progress("view_complete", view["label"] + " measured", views=list(selected),
                         completed=completed, view=name, score=scores[name]["score"], cached=bool(reuse),
                         elapsed_seconds=time.monotonic()-started)
        browser.close()
    if scene_fingerprint() != fingerprint:
        raise RuntimeError("Viewer files changed during evaluation; captures require a fresh run")
    lowest = min(result["score"] for result in scores.values())
    positions = {name: view["pose"]["position"] for name, view in VIEWS.items() if "pose" in view}
    survey = register({"figure5": [7.1, 3.75, 3.2], **positions})
    survey["camera_landmarks"] = reprojection(VIEWS)
    survey["current_model"] = dimensions
    survey["current_shell_at_book_scale_m"] = [round(d*.18, 2) for d in dimensions["shellSpans"]]
    (args.output / "plan-registration.json").write_text(json.dumps(survey, indent=2) + "\n")
    if args.plan:
        draw_registration(args.plan, survey, args.output / "plan-registration.jpg")
    complete = set(scores) == set(VIEWS)
    report = {"version": 3, "views": scores, "score": lowest if complete else None,
              "partial_score": None if complete else lowest,
              "complete": complete, "passed": complete and lowest >= 95,
              "fingerprint": fingerprint, "elapsed_seconds": round(time.monotonic()-started, 2)}
    (args.output / "scores.json").write_text(json.dumps(report, indent=2) + "\n")
    print("Three-view score" if complete else "Selected-view score", lowest, flush=True)
    print("Elapsed seconds", report["elapsed_seconds"], flush=True)
    run_progress("complete", "Full benchmark complete" if complete else "Targeted check complete",
                 views=list(selected), completed=completed, score=lowest, partial=not complete,
                 elapsed_seconds=report["elapsed_seconds"])


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        run_progress("failed", "Benchmark verification failed", detail=str(error)[-1200:])
        raise
