"""Names applications request that Breeze itself does not define (freedesktop naming spec,
common MIME icon names, GTK/legacy aliases). Everything here is themed so nothing falls
through to a foreign icon set."""

MIME_EXTRAS = """
application-x-zip application-zip application-x-zip-compressed application-x-rar application-vnd.rar application-x-7z-compressed
application-x-tar application-gzip application-x-gzip application-x-bzip application-x-bzip2 application-x-xz application-zstd
application-x-lzma application-x-compressed-tar application-x-bzip-compressed-tar application-x-xz-compressed-tar application-x-lha
application-x-cpio application-x-archive application-x-iso application-x-cd-image application-x-raw-disk-image application-x-deb
application-vnd.debian.binary-package application-x-rpm application-x-pacman-package application-x-msi application-x-msdownload
application-x-ms-dos-executable application-x-dosexec application-x-executable application-x-pie-executable application-x-shellscript
application-x-sharedlib application-x-object application-x-appimage application-vnd.appimage application-vnd.flatpak
application-vnd.flatpak.ref application-vnd.snap application-vnd.android.package-archive application-x-apple-diskimage
application-json application-xml application-x-yaml application-yaml application-toml application-javascript application-x-javascript
application-typescript application-x-php application-x-python-code application-x-perl application-x-ruby application-x-java
application-x-java-archive application-x-sql application-sql application-x-sqlite3 application-vnd.sqlite3 application-x-desktop
application-x-theme application-x-font-ttf application-font-woff application-vnd.ms-fontobject
application-vnd.ms-excel application-vnd.ms-powerpoint application-msword application-vnd.ms-word
application-vnd.openxmlformats-officedocument.spreadsheetml.sheet application-vnd.openxmlformats-officedocument.wordprocessingml.document
application-vnd.openxmlformats-officedocument.presentationml.presentation application-vnd.oasis.opendocument.text
application-vnd.oasis.opendocument.spreadsheet application-vnd.oasis.opendocument.presentation application-vnd.oasis.opendocument.graphics
application-vnd.oasis.opendocument.database application-rtf application-postscript application-epub+zip application-x-mobipocket-ebook
application-x-bittorrent application-x-cbz application-x-cbr application-pgp-signature application-pgp-encrypted application-pgp-keys
application-pkcs12 application-x-x509-ca-cert application-x-pem-file application-x-ms-wim application-x-vhd application-x-qemu-disk
application-x-virtualbox-vdi application-vnd.kde.kdenlive application-x-krita application-x-blender application-x-gnumeric
application-x-trash application-octet-stream application-x-zerosize application-x-core application-x-subrip application-x-ms-shortcut
image-jpeg image-png image-gif image-svg+xml image-svg+xml-compressed image-webp image-bmp image-tiff image-x-icon image-vnd.microsoft.icon
image-x-xcf image-heif image-heic image-avif image-jxl image-x-raw image-x-canon-cr2 image-x-adobe-dng image-vnd.adobe.photoshop
image-x-eps image-x-xpixmap image-x-portable-pixmap image-x-tga image-x-exr image-x-dds image-x-psd image-x-krita
audio-mpeg audio-mp3 audio-x-mp3 audio-x-wav audio-wav audio-flac audio-x-flac audio-ogg audio-x-vorbis+ogg audio-x-opus+ogg
audio-mp4 audio-aac audio-x-aac audio-midi audio-x-midi audio-x-ms-wma audio-opus audio-x-mpegurl audio-x-scpls audio-x-aiff
audio-vnd.rn-realaudio audio-x-matroska audio-webm audio-x-ape audio-x-m4a audio-x-wavpack
video-mp4 video-x-matroska video-webm video-mpeg video-quicktime video-x-msvideo video-ogg video-x-flv video-3gpp video-x-ms-wmv
video-vnd.avi video-x-theora+ogg video-mp2t video-x-m4v video-x-ogm+ogg
text-plain text-html text-css text-csv text-markdown text-x-markdown text-x-python text-x-python3 text-x-csrc text-x-chdr text-x-c++src
text-x-c++hdr text-x-java text-javascript text-x-javascript text-x-sh text-x-script text-x-log text-richtext text-calendar text-vcard
text-x-vcard text-xml text-rtf text-x-readme text-x-changelog text-x-copying text-x-makefile text-x-cmake text-x-rust text-x-go
text-x-tex text-x-patch text-x-diff text-x-php text-x-perl text-x-ruby text-x-lua text-x-sql text-x-ini text-x-yaml text-x-toml
text-x-qml text-x-typescript text-x-csharp text-x-kotlin text-x-swift text-x-haskell text-x-scala text-x-r text-x-julia
text-x-dockerfile text-x-gettext-translation text-x-ms-regedit text-x-subrip text-vtt text-tab-separated-values
font-x-generic font-ttf font-otf font-woff font-woff2 font-x-ttf font-x-otf font-sfnt font-collection
inode-directory inode-symlink inode-blockdevice inode-chardevice inode-fifo inode-socket inode-x-generic
x-directory-normal x-directory-remote x-directory-smb-share x-directory-smb-workgroup x-directory-smb-server x-directory-desktop
x-content-audio-cdda x-content-audio-dvd x-content-video-dvd x-content-video-vcd x-content-video-svcd x-content-blank-cd
x-content-blank-dvd x-content-blank-bd x-content-audio-player x-content-image-dcf x-content-unix-software x-content-win32-software
x-content-bootable-media x-content-software x-content-photos x-content-music x-content-blank-media
model-stl model-obj model-gltf+json model-gltf-binary model-3mf model-step model-iges model-x3d+xml
package-x-generic multipart-mixed message-rfc822 message-x-eml message-partial message-news
unknown application-x-generic application-x-unknown
""".split()

# name -> glyph for names that are neither Breeze nor in the hand tables
ACTIONS_EXTRA = {
    # system-tray / applet icons of common utilities
    "battery-profile-balanced": "scale", "flightmode-on": "plane", "flightmode-off": "plane", "firewall-applet": "flame",
    "firewall-applet-error": "flame", "firewall-applet-panic": "flame", "flameshot-tray": "scan", "crow-translate-tray": "languages",
    "kdeconnect-tray": "smartphone", "haguichi": "network", "com.github.ztefn.haguichi": "network", "irc-channel-joined": "messages-square",
    "irc-channel-parted": "messages-square", "kalarm-disabled": "alarm-clock-off", "kalarm-partdisabled": "alarm-clock",
    "klipper": "clipboard", "klipper-password": "key-round", "kpackagekit-important": "package", "kpackagekit": "package",
    "quassel_inactive": "messages-square", "quassel": "messages-square", "showinfo": "info", "software-updates-additional": "download",
    "software-updates-important": "shield-exclamation-point", "software-updates-inactive": "download", "software-updates-release": "rocket",
    "system-software-update": "download", "transmission-tray-icon": "arrow-down-up", "uninstall": "package-minus", "update-busy": "loader",
    "update-none": "check", "zeal-tray": "book-open", "emblem-system-symbolic": "settings", "folder-comic-symbolic": "folder",
    "org.kde.ktpcontactlist": "contact", "org.kde.muonnotifier": "package", "org.kde.plasma.kickofflegacy": "layout-grid",
    "org.kde.plasma.showActivityManager": "layout-grid", "org.kde.plasma.systemmonitor": "activity",
    "org.kde.plasma.systemmonitor.diskactivity": "hard-drive", "org.kde.plasma.systemmonitor.diskusage": "chart-pie",
    "org.kde.plasma.systemmonitor.net": "arrow-up-down",
    "bluetooth": "bluetooth", "bluetooth-active": "bluetooth-connected", "bluetooth-disabled": "bluetooth-off",
    "bluetooth-paired": "bluetooth-connected", "bluetooth-offline": "bluetooth-off", "bluetooth-online": "bluetooth-connected",
    "bluetooth-acquiring": "bluetooth-searching", "bluetooth-connected": "bluetooth-connected", "bluetooth-inactive": "bluetooth-off",
    "bluetooth-disabled-symbolic": "bluetooth-off", "bluetooth-active-symbolic": "bluetooth-connected",
    "wifi": "wifi", "wifi-off": "wifi-off", "wifi-disabled": "wifi-off", "airplane-mode": "plane", "airplane-mode-symbolic": "plane",
    "start-here-symbolic": "layout-grid", "view-app-grid": "layout-grid", "view-app-grid-symbolic": "layout-grid",
    "open-menu": "menu", "open-menu-symbolic": "menu", "pan-down": "chevron-down", "pan-up": "chevron-up", "pan-start": "chevron-left",
    "pan-end": "chevron-right", "pan-down-symbolic": "chevron-down", "pan-up-symbolic": "chevron-up", "pan-start-symbolic": "chevron-left",
    "pan-end-symbolic": "chevron-right", "go-next-rtl": "arrow-left", "object-select-symbolic": "check", "list-drag-handle-symbolic": "grip-vertical",
    "sidebar-show": "panel-left", "sidebar-show-symbolic": "panel-left", "sidebar-show-right-symbolic": "panel-right",
    "send-to": "send", "send-to-symbolic": "send", "emoji-people-symbolic": "user-round", "emoji-nature-symbolic": "leaf",
    "emoji-food-symbolic": "utensils", "emoji-travel-symbolic": "plane", "emoji-activities-symbolic": "volleyball",
    "emoji-objects-symbolic": "lightbulb", "emoji-symbols-symbolic": "hash", "emoji-flags-symbolic": "flag",
    "emoji-recent-symbolic": "clock", "emoji-body-symbolic": "hand", "emote-love-symbolic": "heart",
    "content-loading": "loader", "content-loading-symbolic": "loader", "image-loading-symbolic": "loader",
    "dialog-warning-symbolic": "triangle-exclamation-point", "folder-symbolic": "folder", "folder-open-symbolic": "folder-open",
    "text-x-generic-symbolic": "file-text", "document-open-symbolic": "folder-open", "document-new-symbolic": "file-plus",
    "edit-find-symbolic": "search", "edit-clear-symbolic": "eraser", "edit-undo-symbolic": "undo-2", "edit-redo-symbolic": "redo-2",
    "edit-cut-symbolic": "scissors", "edit-paste-symbolic": "clipboard-paste", "edit-delete-symbolic": "trash",
    "edit-select-all-symbolic": "square-dashed-mouse-pointer", "view-refresh-symbolic": "refresh-cw", "view-more-horizontal-symbolic": "ellipsis",
    "pan-down-large": "chevron-down", "window-restore-symbolic": "minimize-2", "window-maximize-symbolic": "maximize", "window-minimize-symbolic": "minus",
    "applications-system-symbolic": "settings", "preferences-system-symbolic": "settings", "preferences-other-symbolic": "ellipsis",
    "preferences-desktop-symbolic": "monitor", "preferences-desktop-keyboard-symbolic": "keyboard", "preferences-desktop-locale-symbolic": "languages",
    "preferences-desktop-font-symbolic": "type", "preferences-system-network-symbolic": "network", "preferences-system-privacy-symbolic": "shield",
    "preferences-desktop-wallpaper-symbolic": "image", "preferences-desktop-apps-symbolic": "layout-grid", "preferences-desktop-theme-symbolic": "palette",
    "system-users-symbolic": "users", "system-shutdown-symbolic": "power", "avatar-default": "user-round", "avatar-default-symbolic": "user-round",
    "camera-photo-symbolic": "camera", "mail-unread-symbolic": "mail", "mail-read-symbolic": "mail-open", "mail-send-symbolic": "send",
    "appointment-new-symbolic": "calendar-plus", "x-office-calendar-symbolic": "calendar", "x-office-address-book-symbolic": "contact",
    "folder-remote-symbolic": "folder-sync", "user-available-symbolic": "circle-check", "user-away-symbolic": "clock", "user-busy-symbolic": "circle-minus",
    "user-offline-symbolic": "circle", "network-workgroup-symbolic": "network", "computer-symbolic": "monitor",
    "weather-clear-symbolic": "sun", "weather-clear-night-symbolic": "moon", "weather-few-clouds-symbolic": "cloud-sun",
    "weather-overcast-symbolic": "cloud", "weather-showers-symbolic": "cloud-rain", "weather-storm-symbolic": "cloud-lightning",
    "weather-snow-symbolic": "cloud-snow", "weather-fog-symbolic": "cloud-fog",
}

# application-style names
APPS_EXTRA = {"baloo": ("search", "turquoise", False), "org.kde.blinken": ("brain", "amber", False), "blinken": ("brain", "amber", False),
              "kblogger": ("pen-line", "azure", False), "kmouth": ("message-square", "azure", False), "knetattach": ("network", "sky", False),
              "phonon-gstreamer": ("audio-lines", "rose", False), "planetkde": ("globe", "emerald", False), "skrooge-black": ("wallet", "green", True),"start-here": ("layout-grid", "emerald", True), "start-here-viron": ("zap", "emerald", True),
              "start-here-kde": ("orbit", "emerald", True), "start-here-kde-plasma": ("orbit", "emerald", True),
              "application-default-icon": ("app-window", "graphite", False), "application-x-executable-launcher": ("rocket", "emerald", False),
              "applications-other-symbolic": ("ellipsis", "graphite", False), "system-software-install-symbolic": ("package-open", "orange", True),
              "avatar-default-big": ("user-round", "emerald", True)}
