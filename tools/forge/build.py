"""Build the complete Viron Emerald Glass theme tree."""
import os, sys, json, hashlib, shutil, subprocess, collections, re
from . import catalog, render, glyph, std_names

HERE = os.path.dirname(__file__)
UNIVERSE = json.load(open(os.path.join(HERE, "breeze_names.json")))

CTX_DIR = {"apps": "apps", "preferences": "apps", "categories": "categories", "places": "places",
           "mimetypes": "mimetypes", "devices": "devices", "emblems": "emblems", "status": "status",
           "actions": "actions", "applets": "applets", "emotes": "emotes", "animations": "animations"}
PNG_SIZES = [16, 22, 24, 32, 48, 64]
PNG_DIRS = {"apps", "places", "mimetypes", "devices", "categories"}

STATUS_PREFIX = ("network-", "audio-", "battery", "weather-", "notification", "task-", "state-", "software-", "sync-",
                 "security-", "call-", "chat-", "im-", "user-", "dialog-", "mail-", "preferences-", "data-", "process-")
DEVICE_PREFIX = ("drive-", "computer", "input-", "printer", "phone", "camera-", "video-display", "scanner", "smartphone", "tablet", "cpu", "memory")

def extra_dir(name):
    if name.startswith("emblem-"): return "emblems"
    if name.startswith("x-office-") or name.endswith("-x-generic"): return "mimetypes"
    if name.startswith(DEVICE_PREFIX): return "devices"
    if name.startswith(STATUS_PREFIX): return "status"
    return "actions"

def universe(extra=True):
    """dir -> {name: concept-target}. Breeze's own vocabulary plus everything we curate."""
    out = collections.defaultdict(dict)   # (dir) -> name -> (ctx, target)
    for ctx, d in UNIVERSE.items():
        for name, target in d.items():
            out[CTX_DIR[ctx]].setdefault(name, (ctx, target))
    if extra:
        for name in std_names.MIME_EXTRAS:
            if not any(name in out[d] for d in ("mimetypes",)):
                out["mimetypes"].setdefault(name, ("mimetypes", name))
        for name in catalog.APPS:
            out["apps"].setdefault(name, ("apps", name))
        for name in catalog.ACTIONS:
            if not any(name in out[d] for d in out):
                out[extra_dir(name)].setdefault(name, ("actions" if extra_dir(name) == "actions" else
                                                       {"status": "status", "devices": "devices", "emblems": "emblems", "mimetypes": "mimetypes"}[extra_dir(name)], name))
    return out

def safe(name):
    return re.sub(r"[^A-Za-z0-9._+-]", "_", name)

def build(out_dir, with_png=True, only=None):
    shutil.rmtree(out_dir, ignore_errors=True)
    uni = universe()
    manifest = {}
    jobs = []
    stats = collections.Counter()

    for d, names in sorted(uni.items()):
        sdir = os.path.join(out_dir, "scalable", d)
        os.makedirs(sdir, exist_ok=True)
        seen = {}                       # svg-hash -> master name
        specs = {}
        # decide each name's spec; names aliasing a target share the target's spec
        for name, (ctx, target) in sorted(names.items()):
            if only and name not in only: continue
            spec = catalog.resolve(ctx, target if target in names or target != name else name)
            specs[name] = spec
        for name, spec in sorted(specs.items()):
            svg = render.render(spec)
            h = hashlib.sha1(svg.encode()).hexdigest()
            fn = safe(name) + ".svg"
            if h in seen:
                os.symlink(seen[h] + ".svg", os.path.join(sdir, fn))
                stats["alias_" + d] += 1
                manifest[f"{d}/{name}"] = {"master": seen[h], "how": spec.how, "kind": spec.kind, "alias": True}
                continue
            seen[h] = safe(name)
            open(os.path.join(sdir, fn), "w").write(svg)
            stats["master_" + d] += 1
            manifest[f"{d}/{name}"] = {"master": safe(name), "how": spec.how, "glyph": spec.glyph, "palette": spec.palette, "kind": spec.kind}
            if with_png and d in PNG_DIRS and spec.kind == "tile":
                for size in PNG_SIZES:
                    pdir = os.path.join(out_dir, f"{size}x{size}", d)
                    os.makedirs(pdir, exist_ok=True)
                    small = size <= 24
                    src = os.path.join(out_dir, ".tmp", f"{d}__{safe(name)}__{'s' if small else 'f'}.svg")
                    os.makedirs(os.path.dirname(src), exist_ok=True)
                    if not os.path.exists(src):
                        open(src, "w").write(render.render(spec, small=small))
                    jobs.append(f"{src}\t{os.path.join(pdir, safe(name) + '.png')}\t{size}")
        # PNG aliases
        if with_png and d in PNG_DIRS:
            for name in specs:
                m = manifest.get(f"{d}/{name}", {})
                if m.get("alias") and m.get("kind") == "tile" and m["master"] != safe(name):
                    for size in PNG_SIZES:
                        pdir = os.path.join(out_dir, f"{size}x{size}", d)
                        os.makedirs(pdir, exist_ok=True)
                        link = os.path.join(pdir, safe(name) + ".png")
                        if not os.path.lexists(link):
                            os.symlink(m["master"] + ".png", link)
        # -symbolic aliases for GTK-style lookups
        for name in list(specs):
            if name.endswith("-symbolic"): continue
            link = os.path.join(sdir, safe(name) + "-symbolic.svg")
            if not os.path.lexists(link) and d in ("actions", "status", "devices", "places", "emblems", "applets", "categories"):
                os.symlink(os.path.basename(os.path.join(sdir, safe(name) + ".svg")), link)
                stats["symbolic_alias"] += 1

    # render PNGs
    if with_png and jobs:
        with open(os.path.join(out_dir, ".jobs.txt"), "w") as f:
            f.write("\n".join(jobs) + "\n")
        exe = next((c for c in (os.path.join(HERE, "..", "svgrender"), os.path.join(HERE, "..", "tools", "svgrender")) if os.path.exists(c)), None)
        if exe is None:
            print("svgrender not found: PNG exports skipped", file=sys.stderr); return stats, 0
        r = subprocess.run([exe], stdin=open(os.path.join(out_dir, ".jobs.txt")),
                           capture_output=True, text=True, env=dict(os.environ, XDG_RUNTIME_DIR="/tmp"))
        if r.returncode != 0:
            print(r.stderr[-1500:], file=sys.stderr)
        os.remove(os.path.join(out_dir, ".jobs.txt"))
    shutil.rmtree(os.path.join(out_dir, ".tmp"), ignore_errors=True)
    json.dump(manifest, open(os.path.join(out_dir, "manifest.json"), "w"))
    return stats, len(jobs)

if __name__ == "__main__":
    out = sys.argv[1]
    stats, njobs = build(out, with_png="--no-png" not in sys.argv)
    for k, v in sorted(stats.items()): print(f"{k:28s} {v}")
    print("png jobs", njobs)
