"""Curated application identities: icon names | Lucide glyph | palette | flags.

Several icon names may share one identity (legacy name, reverse-DNS id, other
distributions' names). Flags: fill = translucent solid interior.
"""
APPS_TABLE = """
# --- file management / system -------------------------------------------------------------------
system-file-manager org.kde.dolphin dolphin dolphin-plugins org.gnome.Nautilus nautilus thunar pcmanfm pcmanfm-qt nemo caja spacefm org.kde.krusader krusader krusader_user krusader_root doublecmd mc | folder-open | emerald | fill
org.kde.filelight filelight baobab org.gnome.baobab | chart-pie | turquoise
kfind org.kde.kfind catfish | search | azure
org.kde.krename krename | pencil-line | amber
kget org.kde.kget | download | azure
ark org.kde.ark file-roller org.gnome.FileRoller xarchiver peazip engrampa 7zip | archive | orange | fill
partitionmanager org.kde.partitionmanager gparted org.gnome.DiskUtility gnome-disks | hard-drive | graphite
kfloppy | save | graphite
org.kde.kdiskmark kdiskmark | gauge | turquoise
utilities-terminal org.kde.konsole konsole yakuake org.kde.yakuake gnome-terminal org.gnome.Terminal xterm kitty alacritty terminator tilix xfce4-terminal lxterminal foot wezterm org.wezfurlong.wezterm st rxvt urxvt termite cool-retro-term ptyxis org.gnome.Ptyxis | terminal | violet
preferences-system systemsettings org.kde.systemsettings kde-systemsettings kcmshell6 gnome-control-center org.gnome.Settings xfce4-settings-manager lxqt-config | settings | graphite | fill
utilities-system-monitor org.kde.plasma-systemmonitor plasma-systemmonitor ksysguard org.kde.ksysguard htop btop gnome-system-monitor org.gnome.SystemMonitor mate-system-monitor resources net.nokyan.Resources | activity | turquoise
utilities-energy-monitor powertop | zap | lime
utilities-log-viewer org.kde.kinfocenter kinfocenter ksystemlog org.kde.ksystemlog | scroll-text | graphite
hwinfo lshw lshw-gtk hardinfo | cpu | graphite
org.kde.discover plasma-discover muondiscover muon system-software-install system-software-update gnome-software org.gnome.Software pamac-manager org.manjaro.pamac.manager synaptic bauh | package-open | orange | fill
system-run krunner org.kde.krunner | terminal | graphite
org.kde.kmenuedit kmenuedit alacarte | list | graphite
org.kde.kwalletmanager5 kwalletmanager org.kde.kwalletmanager | wallet | amber | fill
org.kde.kleopatra kleopatra | key-round | teal
kgpg org.kde.kgpg seahorse org.gnome.seahorse.Application | key-round | teal
org.kde.kuser kuser users-admin | users | indigo
firewall-config firewalld gufw | flame | crimson
org.kde.klipper klipper copyq | clipboard | amber
kmag org.kde.kmag | zoom-in | sky
kruler org.kde.kruler | ruler | amber
kcolorchooser org.kde.kcolorchooser | pipette | magenta
kfontview org.kde.kfontview fontforge font-manager gnome-font-viewer | type | indigo
accessories-character-map org.kde.kcharselect kcharselect gucharmap gnome-characters org.gnome.Characters | languages | indigo
accessories-calculator org.kde.kcalc kcalc gnome-calculator org.gnome.Calculator galculator qalculate-gtk qalculate-qt speedcrunch | calculator | graphite | fill
org.kde.spectacle spectacle ksnapshot flameshot org.flameshot.Flameshot gnome-screenshot shutter | scan | crimson
org.kde.kcron kcron | clock | indigo
org.kde.ktimetracker ktimetracker | timer | indigo
kronometer org.kde.kronometer | timer | amber
kteatime org.kde.kteatime | coffee | orange
kalarm org.kde.kalarm | alarm-clock | crimson
org.kde.sweeper sweeper bleachbit | brush-cleaning | lime
org.kde.kdeconnect kdeconnect kdeconnect-app kdeconnect-sms | smartphone | green
org.kde.kio_admin | shield | graphite
org.kde.plasma.vault plasmavault | lock-keyhole | teal | fill
org.kde.ksystemlog | scroll-text | graphite
org.kde.kinfocenter | info | azure
fingerprint-gui | fingerprint-pattern | teal
# --- documents / office -------------------------------------------------------------------------
okular org.kde.okular evince org.gnome.Evince atril zathura mupdf foxitreader | book-open | azure | fill
kate org.kde.kate gedit org.gnome.gedit mousepad pluma xed geany leafpad scribes | file-pen | azure
kwrite org.kde.kwrite | file-pen | sky
accessories-text-editor text-editor org.gnome.TextEditor kwrite-text featherpad | notebook-pen | azure
knotes org.kde.knotes org.kde.kjots kjots xpad | sticky-note | amber | fill
office-address-book kaddressbook org.kde.kaddressbook | contact | magenta
kontact org.kde.kontact | inbox | indigo
kmail org.kde.kmail2 kmail2 internet-mail mail-client evolution org.gnome.Evolution geary org.gnome.Geary claws-mail sylpheed | mail | magenta | fill
thunderbird org.mozilla.Thunderbird net.thunderbird.Thunderbird betterbird | mail-open | azure | fill
korganizer org.kde.korganizer office-calendar view-calendar-tasks calindori org.kde.calindori gnome-calendar org.gnome.Calendar | calendar-days | indigo | fill
zanshin org.kde.zanshin korg-todo planwork plan org.kde.plan | list-checks | green
akregator org.kde.akregator alligator org.kde.alligator liferea newsflash | rss | orange
kmymoney org.kde.kmymoney skrooge org.kde.skrooge gnucash homebank | wallet | green | fill
libreoffice-writer libreoffice-startcenter libreoffice office-document abiword calligrawords words org.kde.calligrawords onlyoffice-desktopeditors org.onlyoffice.desktopeditors wps-office-wps | file-text | azure | fill
libreoffice-calc office-spreadsheet gnumeric calligrasheets sheets org.kde.calligrasheets wps-office-et | file-spreadsheet | green | fill
libreoffice-impress office-presentation calligrastage stage org.kde.calligrastage wps-office-wpp | presentation | orange | fill
libreoffice-draw libreoffice-base libreoffice-math karbon org.kde.karbon | pen-tool | amber
kile org.kde.kile texmaker texstudio lyx lyx-sym | sigma | indigo
labplot labplot2 org.kde.labplot2 | chart-line | turquoise
kexi org.kde.kexi | database | azure
cantor org.kde.cantor octave rocs org.kde.rocs | sigma | violet
kalgebra org.kde.kalgebra kmplot org.kde.kmplot geogebra | chart-line | indigo
step org.kde.step | atom | sky
kalzium org.kde.kalzium | flask-conical | lime
kstars org.kde.kstars stellarium | telescope | indigo
kig org.kde.kig | compass | green
kbruch org.kde.kbruch | divide | orange
kgeography org.kde.kgeography marble org.kde.marble | globe | green
kiten org.kde.kiten | languages | rose
kanagram khangman org.kde.khangman | spell-check | amber
kwordquiz parley org.kde.parley artikulate org.kde.artikulate lokalize org.kde.lokalize translate crow-translate | languages | indigo
gcompris-qt org.kde.gcompris gcompris | graduation-cap | amber
ktouch org.kde.ktouch | keyboard | azure
minuet org.kde.minuet | audio-waveform | rose
okteta org.kde.okteta ghex | binary | graphite
umbrello org.kde.umbrello | workflow | violet
# --- internet ------------------------------------------------------------------------------------
internet-web-browser web-browser browser org.kde.falkon falkon konqueror org.kde.konqueror rekonq qupzilla epiphany org.gnome.Epiphany midori | globe | azure
firefox org.mozilla.firefox firefox-esr firefox-developer-edition firefox-nightly librewolf io.gitlab.librewolf-community waterfox floorp one.ablaze.floorp zen zen-browser app.zen_browser.zen | flame | orange
chromium chromium-browser org.chromium.Chromium google-chrome com.google.Chrome ungoogled-chromium io.github.ungoogled_software.ungoogled_chromium | circle-dot | azure
brave-browser com.brave.Browser brave | shield | orange | fill
vivaldi vivaldi-stable com.vivaldi.Vivaldi | compass | crimson
opera opera-stable com.opera.Opera | circle | crimson
microsoft-edge com.microsoft.Edge | waves-horizontal | sky
tor-browser torbrowser-launcher com.github.micahflee.torbrowser-launcher | eye-off | violet
konversation org.kde.konversation hexchat | messages-square | green
kopete org.kde.kopete telepathy-kde pidgin empathy | message-circle | sky | fill
choqok org.kde.choqok blogilo org.kde.blogilo | message-circle-heart | sky
ktorrent org.kde.ktorrent qbittorrent org.qbittorrent.qBittorrent transmission transmission-gtk transmission-qt deluge org.deluge_torrent.deluge | arrow-down-up | green
filezilla org.filezilla_project.Filezilla | cloud-upload | crimson
krdc org.kde.krdc remmina org.remmina.Remmina | monitor-smartphone | azure
krfb org.kde.krfb | monitor-up | azure
smb4k org.kde.smb4k | network | graphite
kdeconnect-indicator | smartphone | green
neochat org.kde.neochat element element-desktop im.riot.Riot fractal org.gnome.Fractal nheko | message-square | emerald | fill
telegram telegram-desktop org.telegram.desktop org.telegram.desktop.desktop telegramdesktop | send | sky | fill
signal signal-desktop org.signal.Signal | message-circle | azure | fill
discord com.discordapp.Discord discord-canary vesktop dev.vencord.Vesktop | gamepad-2 | indigo
slack com.slack.Slack | hash | magenta
skype com.skype.Client | phone | sky
zoom us.zoom.Zoom zoom-us | video | azure | fill
teams teams-for-linux com.microsoft.Teams | users | indigo
whatsapp whatsapp-desktop-linux com.rtosta.zapzap | message-circle | green | fill
thunderbird-esr | mail-open | azure
dropbox com.dropbox.Client | box | azure | fill
nextcloud com.nextcloud.desktopclient.nextcloud nextcloud-desktop | cloud | azure | fill
owncloud | cloud | sky | fill
syncthing syncthing-gtk com.github.zocker_160.SyncThingy | refresh-cw | azure
megasync | cloud | crimson | fill
anydesk | monitor-smartphone | crimson
teamviewer | monitor-smartphone | azure
# --- graphics -------------------------------------------------------------------------------------
gwenview org.kde.gwenview ristretto eog org.gnome.eog loupe org.gnome.Loupe viewnior nomacs feh gpicview | images | amber | fill
digikam org.kde.digikam showfoto org.kde.showfoto kphotoalbum org.kde.kphotoalbum shotwell org.gnome.Shotwell darktable org.darktable.Darktable rawtherapee | aperture | amber
kolourpaint org.kde.kolourpaint mypaint org.mypaint.MyPaint pinta com.github.PintaProject.Pinta | paintbrush | magenta
krita org.kde.krita | brush | magenta | fill
gimp org.gimp.GIMP gimp-2.10 | paintbrush-vertical | orange
inkscape org.inkscape.Inkscape | pen-tool | graphite | fill
blender org.blender.Blender | box | orange | fill
kdenlive org.kde.kdenlive | clapperboard | azure | fill
openshot openshot-qt org.openshot.OpenShot shotcut org.shotcut.Shotcut olive org.olivevideoeditor.Olive pitivi org.pitivi.Pitivi flowblade davinci-resolve | film | crimson
obs com.obsproject.Studio obs-studio | radio | graphite | fill
kamoso org.kde.kamoso cheese org.gnome.Snapshot | camera | rose | fill
skanlite org.kde.skanlite skanpage org.kde.skanpage simple-scan org.gnome.SimpleScan xsane | scan-text | graphite
kcachegrind org.kde.kcachegrind massif-visualizer | chart-column | violet
kimagemapeditor kipi-panorama kipi-expoblending kipi-dngconverter photolayoutseditor | image-plus | amber
scribus | newspaper | violet
freecad org.freecad.FreeCAD | cuboid | azure
openscad | cuboid | amber
darktable-symbolic | aperture | amber
# --- multimedia -----------------------------------------------------------------------------------
vlc org.videolan.VLC | cone | orange | fill
mpv io.mpv.Mpv mpv-symbolic celluloid io.github.celluloid_player.Celluloid smplayer org.smplayer.SMPlayer haruna org.kde.haruna | circle-play | violet
dragonplayer org.kde.dragonplayer kaffeine org.kde.kaffeine kmplayer totem org.gnome.Totem parole plasma-media-center | circle-play | rose | fill
elisa org.kde.elisa amarok org.kde.amarok juk org.kde.juk vvave org.kde.vvave rhythmbox org.gnome.Rhythmbox clementine strawberry org.strawberrymusicplayer.strawberry lollypop deadbeef audacious | headphones | rose | fill
spotify com.spotify.Client | audio-lines | green | fill
kmix org.kde.kmix multimedia-volume-control pavucontrol org.pulseaudio.pavucontrol pwvucontrol helvum qpwgraph org.rncbc.qpwgraph | sliders-vertical | rose
audacity org.audacityteam.Audacity | audio-waveform | orange
kwave org.kde.kwave | audio-waveform | indigo
ardour ardour8 org.ardour.Ardour lmms io.lmms.LMMS | audio-lines | crimson
k3b org.kde.k3b brasero org.gnome.Brasero xfburn | disc-3 | crimson | fill
handbrake fr.handbrake.ghb | film | orange
kid3 kid3-qt picard org.musicbrainz.Picard easytag | tags | rose
subtitlecomposer org.kde.subtitlecomposer | captions | sky
kodi tv.kodi.Kodi | tv | azure | fill
plex plexmediaplayer | tv-minimal-play | amber
jellyfin | tv-minimal-play | violet
# --- development ---------------------------------------------------------------------------------
kdevelop org.kde.kdevelop | code-xml | violet
code visual-studio-code com.visualstudio.code code-oss vscodium com.vscodium.codium codium | code-xml | azure
cuttlefish org.kde.cuttlefish | sparkles | amber
kapptemplate org.kde.kapptemplate | blocks | violet
kdesrc-build | hammer | graphite
kdesvn org.kde.kdesvn cervisia | git-branch | violet
kdiff3 org.kde.kdiff3 meld org.gnome.meld | git-compare | green
qtcreator org.qt-project.qtcreator QtProject-qtcreator | code | green | fill
qtdesigner designer-qt6 designer-qt5 assistant-qt6 linguist-qt6 | layout-template | green
sublime_text sublime-text com.sublimetext.three | file-code | orange
atom | atom | lime
emacs org.gnu.emacs | file-code | violet
vim gvim nvim neovide | file-code | green
intellij-idea-community intellij-idea-ultimate com.jetbrains.IntelliJ-IDEA-Community | braces | crimson
pycharm pycharm-community com.jetbrains.PyCharm-Community | braces | green
clion webstorm phpstorm goland rider rubymine datagrip android-studio com.google.AndroidStudio | braces | violet
eclipse | code | indigo
arduino arduino-ide cc.arduino.IDE2 | cpu | turquoise
godot org.godotengine.Godot | gamepad-2 | azure
postman com.getpostman.Postman insomnia rest.insomnia.Insomnia | send | orange
docker docker-desktop com.docker.Docker podman podman-desktop io.podman_desktop.PodmanDesktop | container | azure | fill
virtualbox virt-manager org.virt_manager.virt-manager vmware-workstation gnome-boxes org.gnome.Boxes qemu | server | azure
wireshark org.wireshark.Wireshark | activity | azure
putty | terminal | graphite
git gitg org.gnome.gitg gitk git-cola lazygit github-desktop io.github.shiftey.Desktop gitkraken | git-branch | orange
dialog-scripts | file-terminal | violet
kirigami-gallery org.kde.kirigami2.gallery kde-frameworks kdeapp | layers | azure
kuiviewer kxstitch org.kde.kxstitch | layout-template | amber
symboleditor | pencil-ruler | green
juliabackend | sigma | violet
massif | chart-column | violet
# --- games ----------------------------------------------------------------------------------------
steam com.valvesoftware.Steam steam-launcher | gamepad-2 | azure | fill
lutris net.lutris.Lutris | gamepad-2 | orange
heroic com.heroicgameslauncher.hgl | swords | violet
bottles com.usebottles.bottles | wine | magenta
wine winecfg | wine | crimson
minecraft minecraft-launcher prismlauncher org.prismlauncher.PrismLauncher | pickaxe | green | fill
retroarch org.libretro.RetroArch | joystick | graphite
kpat org.kde.kpat | spade | green | fill
kmahjongg org.kde.kmahjongg kshisen org.kde.kshisen kajongg org.kde.kajongg | layout-grid | amber
kblocks org.kde.kblocks katomic org.kde.katomic kgoldrunner kdiamond org.kde.kdiamond kjumpingcube kbreakout org.kde.kbreakout klines org.kde.klines kapman org.kde.kapman | blocks | indigo
kmines org.kde.kmines bomber org.kde.bomber granatier org.kde.granatier kolf org.kde.kolf | bomb | crimson
knights org.kde.knights kfourinline org.kde.kfourinline bovo org.kde.bovo ksirk org.kde.ksirk | crown | amber
fifteenpuzzle org.kde.kpuzzle kiriki org.kde.kiriki skladnik org.kde.skladnik kblackbox | puzzle | indigo
# --- viron ecosystem -----------------------------------------------------------------------------
viron-installer calamares org.fedoraproject.AnacondaInstaller ubiquity-kde usb-creator-kde | hard-drive-download | emerald | fill
viron-update | refresh-cw | emerald
viron-backup | database-backup | turquoise
viron-companion | smartphone-nfc | emerald
viron-nexus | network | turquoise
viron-package-manager | package-open | emerald | fill
viron-storage | cloud | turquoise | fill
viron-flash org.cossenic.viron-flash | zap | emerald | fill
# --- misc ----------------------------------------------------------------------------------------
system-help help-browser help-about khelpcenter org.kde.khelpcenter yelp org.gnome.Yelp | circle-question-mark | azure
application-menu applications-all plugins | layout-grid | graphite
globe | globe | azure
plasma-mobile-phone plasma-nano latte-dock plank wayland xorg kwin org.kde.kwin | layout-dashboard | graphite
sharedlib | puzzle | graphite
network-bluetooth blueman blueman-manager org.blueman.Blueman bluedevil org.kde.bluedevil-wizard | bluetooth | azure | fill
kgeography-symbolic | globe | green
ktip org.kde.ktip | lightbulb | amber
org.kde.kontrast kontrast | contrast | graphite
org.kde.Ikona ikona | image | magenta
org.kde.kongress kongress | presentation | indigo
ktrip org.kde.ktrip | bus | azure
puremaps org.kde.puremaps itinerary org.kde.itinerary | map | green
buho org.kde.buho nota org.kde.nota | notebook-pen | amber
homerun | layout-grid | azure
kirogi org.kde.kirogi | drone | azure
ktnef org.kde.ktnef | mail | graphite
kde-im-log-viewer | messages-square | graphite
kgamma org.kde.kgamma | sun-medium | amber
input-mouse | mouse | graphite
ntfs-config | hard-drive | graphite
"""
