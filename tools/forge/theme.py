"""index.theme generation from the directories that actually exist."""
import os

CONTEXT = {"apps": "Applications", "categories": "Categories", "places": "Places", "mimetypes": "MimeTypes",
           "devices": "Devices", "emblems": "Emblems", "status": "Status", "actions": "Actions",
           "applets": "Applets", "emotes": "Emotes", "animations": "Animations"}
SCALABLE_SIZE = {"apps": 64, "categories": 48, "places": 64, "mimetypes": 64, "devices": 64, "emblems": 22,
                 "status": 24, "actions": 24, "applets": 22, "emotes": 22, "animations": 22}

def write_index(root, name="Viron Emerald Glass", version="2.0"):
    dirs, blocks = [], []
    # fixed-size raster directories (tiles only)
    for entry in sorted(os.listdir(root)):
        if "x" in entry and entry.split("x")[0].isdigit() and os.path.isdir(os.path.join(root, entry)):
            size = int(entry.split("x")[0])
            for d in sorted(os.listdir(os.path.join(root, entry))):
                rel = f"{entry}/{d}"
                dirs.append(rel)
                blocks.append(f"[{rel}]\nSize={size}\nContext={CONTEXT[d]}\nType=Fixed\n")
    for d in sorted(os.listdir(os.path.join(root, "scalable"))):
        rel = f"scalable/{d}"
        dirs.append(rel)
        blocks.append(f"[{rel}]\nSize={SCALABLE_SIZE[d]}\nMinSize=8\nMaxSize=512\nContext={CONTEXT[d]}\nType=Scalable\n")
    head = f"""[Icon Theme]
Name={name}
Comment=A translucent glass squircle icon system for Viron OS and KDE Plasma. Covers the complete Breeze icon vocabulary, KDE applications, file types, places and devices.
Inherits=breeze,hicolor
Example=folder
FollowsColorScheme=true
DesktopDefaultSize=48
ToolbarDefaultSize=22
ToolbarSizes=16,22,24,32
MainToolbarDefaultSize=22
MainToolbarSizes=16,22,24,32
SmallDefaultSize=16
SmallSizes=16,22
PanelDefaultSize=32
PanelSizes=16,22,32,48,64
DialogDefaultSize=32
DialogSizes=16,22,32,48,64,128
Directories={",".join(dirs)}

"""
    open(os.path.join(root, "index.theme"), "w").write(head + "\n".join(blocks))
