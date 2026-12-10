# Tema Cyberpunk 2077 :: Fluxbox

> Documentação completa do tema Cyberpunk 2077 aplicado ao Fluxbox (MiniOS).
> Gerado em 08/12/2026 · máquina `ronin` · diretório base `/home/ronin`.
>
> Este documento reúne **toda a configuração** do tema: Fluxbox (init, keys,
> menu, estilo, startup), terminal (xterm/kitty), GTK 2/3, painel XFCE,
> gerenciador de arquivos, scripts auxiliares e recursos (wallpaper, sons,
> ícones, cursor).

---

## Visão geral

O tema Cyberpunk 2077 transforma a sessão Fluxbox em uma interface inspirada
em Night City:

- **Fluxbox** com estilo próprio (`~/.fluxbox/styles/Cyberpunk2077`), bordas
  ciano neon, títulos amarelos e menus escuros.
- **Fundo de tela** gerado por script Python puro (`cyberpunk2077.png`).
- **Som de inicialização** sintetizado por script Python (`startup.wav`).
- **Sons de eventos** sintetizados em Python (`window-open.wav`,
  `files-open.wav`, `terminal-open.wav`, `shutdown.wav`, `error*.wav`), tocados
  ao abrir janelas e terminais, ao desligar/reiniciar e quando um comando falha.
- **Menu de aplicativos** próprio (`cyber-menu`) e **widget de desktop**
  (`cyber-widget`) com CPU, RAM, bateria, clima e relógio.
- **Widget de energia** (`cyber-power-widget`) com botões de **Reiniciar** e
  **Desligar**, com confirmação estilizada.
- **Widget de rádio** (`cyber-radio-widget`) com trilhas synthwave originais
  inspiradas em Night City, player (play/pause/anterior/próxima/parar) e
  controle de volume, todo no visual Cyberpunk 2077.
- **Boot animation** (Plymouth) com animações de inicialização, desligamento
  e reinício no estilo Night City.
- **Terminais** (xterm e kitty) com a paleta de cores do jogo.
- **GTK** com o tema `materia-cyberpunk-neon`, ícones `Cyberpunk` e cursor
  `NEURODANCE-CURSOR`.
- **Painel XFCE** translúcido na parte inferior, integrado ao Fluxbox.

---

## Paleta de cores

| Nome | Hex | Uso no tema |
|---|---|---|
| Amarelo Neon | `#FCEE0A` | Destaque principal, título ativo, relógio, hover de botões |
| Ciano Neon | `#00F0FF` | Bordas, texto inativo, foco de menu |
| Magenta | `#FF2A6D` | Alertas, bell do terminal |
| Vermelho | `#FF003C` | Erros, bell |
| Verde | `#00FF9F` | Sucesso (paleta de terminal) |
| Azul | `#00B3FF` | Paleta de terminal |
| Rosa/Magenta | `#FF00A0` | Paleta de terminal |
| Fundo Principal | `#0A0A0F` | Toolbar, menus, terminais |
| Fundo Secundário | `#12121A` | Janelas inativas, color0 |
| Texto Claro | `#E6E6F0` | Texto principal |
| Texto Apagado | `#5A5A6A` | Itens desabilitados |

## Fontes

| Fonte | Uso |
|---|---|
| **Orbitron** | Títulos de menu, relógio da toolbar |
| **Rajdhani** | Interface em geral (menus, janelas, toolbar, desktop) |
| **Share Tech Mono** | Terminais (xterm e kitty) |

---

## Estrutura de arquivos

```
~/
├── .Xresources                         # Terminais xterm, cursor, Xft
├── .gtkrc-2.0                          # Tema GTK 2
├── .xinitrc                            # Sessão X
├── restaurar-gui.sh                    # Reinicia a sessão gráfica
├── cyberpunk-plymouth-theme/           # Boot animation (Plymouth)
│   ├── cyberpunk2077.plymouth          # Declaração do tema
│   ├── cyberpunk2077.script            # Animação de boot/desligamento
│   ├── yellow.png cyan.png ...         # Retângulos de cor (assets)
│   ├── instalar.sh                    # Instala o tema no sistema
│   ├── desinstalar.sh                 # Remove o tema
│   └── LEIA-ME.md                     # Instruções
├── .fluxbox/
│   ├── init                            # Configuração principal do Fluxbox
│   ├── keys                            # Atalhos de teclado
│   ├── menu                            # Menu raiz
│   ├── overlay                         # Overlay do estilo
│   ├── startup                         # Script de inicialização da sessão
│   ├── windowmenu                    # Menu de contexto das janelas
│   ├── backgrounds/
│   │   ├── cyberpunk2077.png           # Wallpaper gerado
│   │   └── make_cyberpunk_wallpaper.py # Gerador do wallpaper
│   └── styles/Cyberpunk2077/
│       ├── theme.cfg                   # Estilo do Fluxbox
│       └── pixmaps/*.xpm               # Botões (close/min/max)
├── .config/
│   ├── kitty/kitty.conf                 # Terminal kitty
│   ├── gtk-3.0/settings.ini             # Tema GTK 3
│   ├── gtk-3.0/gtk.css                  # Ajustes CSS GTK 3
│   ├── pcmanfm/default/                # Desktop (papel de parede/ícones)
│   ├── volumeicon/volumeicon           # Ícone de volume
│   └── xfce4/                          # Painel XFCE
├── .local/
│   ├── bin/
│   │   ├── cyber-menu                  # Menu de aplicativos Cyberpunk
│   │   ├── cyber-menu-sync             # Injeta o menu no Fluxbox
│   │   ├── cyber-power-widget          # Widget Reiniciar/Desligar
│   │   ├── cyber-radio-widget          # Widget de rádio synthwave
│   │   ├── cyber-widget                # Widget de desktop
│   │   ├── cyber-sound                 # Toca sons de evento (ALSA/aplay)
│   │   ├── cyber-window-sounds         # Sons ao abrir janelas (xprop)
│   │   └── opencode-widget             # Widget do OpenCode
│   └── share/sounds/cyberpunk/
│       ├── startup.wav                 # Som de inicialização
│       ├── make_startup_sound.py       # Gerador do som de inicialização
│       ├── make_event_sounds.py        # Gerador dos sons de evento
│       ├── radio/                      # Trilhas da rádio (WAV)
│       │   ├── make_radio_tracks.py    # Gerador das trilhas synthwave
│       │   ├── track-01-neon-rain.wav
│       │   ├── track-02-arasaka-chrome.wav
│       │   ├── track-03-afterlife.wav
│       │   ├── track-04-blackwall-breach.wav
│       │   ├── track-05-badlands-drive.wav
│       │   ├── track-06-jig-jig-street.wav
│       │   ├── track-07-soulkiller.wav
│       │   ├── track-08-ghost-town.wav
│       │   ├── track-09-chooh2-overdrive.wav
│       │   └── track-10-alt-cunningham.wav
│       ├── window-open.wav             # Abrir janela comum
│       ├── files-open.wav              # Abrir gerenciador de arquivos
│       ├── terminal-open.wav           # Abrir kitty/xterm
│       ├── shutdown.wav                # Desligar ou reiniciar
│       ├── error.wav                   # Erro genérico
│       ├── error-notfound.wav          # Comando não encontrado (127)
│       ├── error-perm.wav              # Permissão negada (126)
│       └── error-interrupt.wav         # Ctrl-C (130)
├── .themes/materia-cyberpunk-neon/      # Tema GTK
└── .icons/
    ├── Cyberpunk/                      # Tema de ícones
    └── NEURODANCE-CURSOR/              # Tema de cursor
```

## 1. Fluxbox

Configuração do gerenciador de janelas: comportamento, atalhos, menu, estilo e sessão.


### 1.1 init (configuração principal)

**Arquivo:** `~/.fluxbox/init`

````ini
session.screen0.slit.maxOver:	false
session.screen0.slit.placement:	TopLeft
session.screen0.slit.layer:	Dock
session.screen0.slit.onhead:	0
session.screen0.slit.acceptKdeDockapps:	true
session.screen0.slit.alpha:	255
session.screen0.slit.autoHide:	false
session.screen0.menu.alpha:	255
session.screen0.clientMenu.usePixmap:	true
session.screen0.tab.placement:	TopLeft
session.screen0.tab.width:	64
session.screen0.toolbar.maxOver:	false
session.screen0.toolbar.tools:	
session.screen0.toolbar.autoHide:	false
session.screen0.toolbar.widthPercent:	100
session.screen0.toolbar.alpha:	255
session.screen0.toolbar.visible:	false
session.screen0.toolbar.placement:	BottomCenter
session.screen0.toolbar.layer:	Dock
session.screen0.toolbar.height:	0
session.screen0.toolbar.onhead:	1
session.screen0.tabs.usePixmap:	false
session.screen0.tabs.maxOver:	true
session.screen0.tabs.intitlebar:	true
session.screen0.window.focus.alpha:	255
session.screen0.window.unfocus.alpha:	255
session.screen0.iconbar.usePixmap:	true
session.screen0.iconbar.alignment:	Left
session.screen0.iconbar.iconTextPadding:	10
session.screen0.iconbar.mode:	{static groups} (workspace)
session.screen0.iconbar.iconWidth:	128
session.screen0.titlebar.left:	
session.screen0.titlebar.right:	Minimize Maximize Close 
session.screen0.clickRaises:	true
session.screen0.maxIgnoreIncrement:	false
session.screen0.workspacewarping:	true
session.screen0.colPlacementDirection:	TopToBottom
session.screen0.maxDisableMove:	false
session.screen0.rowPlacementDirection:	LeftToRight
session.screen0.focusNewWindows:	true
session.screen0.autoRaise:	true
session.screen0.opaqueMove:	true
session.screen0.maxDisableResize:	false
session.screen0.tabFocusModel:	ClickToTabFocus
session.screen0.tooltipDelay:	500
session.screen0.fullMaximization:	false
session.screen0.noFocusWhileTypingDelay:	0
session.screen0.strftimeFormat:	%H:%M
session.screen0.workspaces:	4
session.screen0.allowRemoteActions:	true
session.screen0.focusModel:	ClickFocus
session.screen0.windowMenu:	~/.fluxbox/windowmenu
session.screen0.workspaceNames:	Workspace 1             Ctrl+F1,Workspace 2             Ctrl+F2,Workspace 3             Ctrl+F3,Workspace 4             Ctrl+F4,
session.screen0.edgeSnapThreshold:	10
session.screen0.showwindowposition:	false
session.screen0.defaultDeco:	NORMAL
session.screen0.menuDelay:	200
session.screen0.windowPlacement:	RowMinOverlapPlacement
session.screen0.focusSameHead:	false
session.screen0.workspacewarping:	false
session.keyFile:	~/.fluxbox/keys
session.menuFile:	~/.fluxbox/menu
session.styleFile:	/home/ronin/.fluxbox/styles/Cyberpunk2077
session.colorsPerChannel:	4
session.forcePseudoTransparency:	false
session.ignoreBorder:	false
session.doubleClickInterval:	250
session.appsFile:	~/.fluxbox/apps
session.tabPadding:	0
session.cacheLife:	5
session.cacheMax:	200
session.styleOverlay:	~/.fluxbox/overlay
session.autoRaiseDelay:	250
session.slitlistFile:	~/.fluxbox/slitlist
session.tabsAttachArea:	Window
session.configVersion:	13
````


### 1.2 keys (atalhos)

**Arquivo:** `~/.fluxbox/keys`

````config
# click on the desktop to get menus
OnDesktop Mouse1 :MacroCmd {WindowMenu} {HideMenus}
OnDesktop Mouse2 :WorkspaceMenu
OnDesktop Mouse3 :RootMenu
# PCManFM handles the desktop context menu; retain access to the Fluxbox menu.
Control Mod1 space :RootMenu

# scroll on the desktop to change workspaces
#OnDesktop Mouse4 :PrevWorkspace
#OnDesktop Mouse5 :NextWorkspace

# scroll on the toolbar to change current window
#OnToolbar Mouse4 :PrevWindow {static groups} (iconhidden=no)
#OnToolbar Mouse5 :NextWindow {static groups} (iconhidden=no)

# alt + left/right click to move/resize a window
OnWindow Mod1 Mouse1 :MacroCmd {Raise} {Focus} {StartMoving}
OnWindowBorder Move1 :StartMoving

OnWindow Mod1 Mouse3 :MacroCmd {Raise} {Focus} {StartResizing NearestCorner}
OnLeftGrip Move1 :StartResizing bottomleft
OnRightGrip Move1 :StartResizing bottomright

# alt + middle click to lower the window
OnWindow Mod1 Mouse2 :Lower

# control-click a window's titlebar and drag to attach windows
OnTitlebar Control Mouse1 :StartTabbing

# double click on the titlebar to shade
OnTitlebar Double Mouse1 :Maximize

# left click on the titlebar to move the window
OnTitlebar Mouse1 :MacroCmd {Raise} {Focus} {ActivateTab} {StartMoving}
OnTitlebar Move1  :StartMoving

# middle click on the titlebar to lower
OnTitlebar Mouse2 :Lower

# right click on the titlebar for a menu of options
OnTitlebar Mouse3 :WindowMenu

# alt-tab
Mod1 Tab :NextWindow {groups} (workspace=[current])
Mod1 Shift Tab :PrevWindow {groups} (workspace=[current])

# cycle through tabs in the current window
Mod4 Tab :NextTab
Mod4 Shift Tab :PrevTab

# go to a specific tab in the current window
Mod4 1 :Tab 1
Mod4 2 :Tab 2
Mod4 3 :Tab 3
Mod4 4 :Tab 4
Mod4 5 :Tab 5
Mod4 6 :Tab 6
Mod4 7 :Tab 7
Mod4 8 :Tab 8
Mod4 9 :Tab 9

# open a terminal
Mod1 F1 :Exec xterm

# open a dialog to run programs
Mod1 F2 :Exec fbappselect >>/var/log/fbappselect.log 2>&1

# volume settings, using common keycodes
# if these don't work, use xev to find out your real keycodes
176 :Exec amixer sset Master,0 1+
174 :Exec amixer sset Master,0 1-
160 :Exec amixer sset Master,0 toggle

# current window commands
Mod1 F4 :Close
Mod1 F5 :Kill
Mod1 F9 :Minimize
Mod1 F10 :Maximize
Mod1 F11 :Fullscreen

# open the window menu
Mod1 space :WindowMenu

# exit fluxbox
Control Mod1 Delete :Exit

# change to previous/next workspace
Control Mod1 Left :PrevWorkspace
Control Mod1 Right :NextWorkspace

# send the current window to previous/next workspace
Mod4 Left :SendToPrevWorkspace
Mod4 Right :SendToNextWorkspace

# send the current window and follow it to previous/next workspace
Control Mod4 Left :TakeToPrevWorkspace
Control Mod4 Right :TakeToNextWorkspace

# change to a specific workspace
Control F1 :Workspace 1
Control F2 :Workspace 2
Control F3 :Workspace 3
Control F4 :Workspace 4
Control F5 :Workspace 5
Control F6 :Workspace 6
Control F7 :Workspace 7
Control F8 :Workspace 8
Control F9 :Workspace 9
Control F10 :Workspace 10
Control F11 :Workspace 11
Control F12 :Workspace 12

# send the current window to a specific workspace
Mod4 F1 :SendToWorkspace 1
Mod4 F2 :SendToWorkspace 2
Mod4 F3 :SendToWorkspace 3
Mod4 F4 :SendToWorkspace 4
Mod4 F5 :SendToWorkspace 5
Mod4 F6 :SendToWorkspace 6
Mod4 F7 :SendToWorkspace 7
Mod4 F8 :SendToWorkspace 8
Mod4 F9 :SendToWorkspace 9
Mod4 F10 :SendToWorkspace 10
Mod4 F11 :SendToWorkspace 11
Mod4 F12 :SendToWorkspace 12

# send the current window and change to a specific workspace
Control Mod4 F1 :TakeToWorkspace 1
Control Mod4 F2 :TakeToWorkspace 2
Control Mod4 F3 :TakeToWorkspace 3
Control Mod4 F4 :TakeToWorkspace 4
Control Mod4 F5 :TakeToWorkspace 5
Control Mod4 F6 :TakeToWorkspace 6
Control Mod4 F7 :TakeToWorkspace 7
Control Mod4 F8 :TakeToWorkspace 8
Control Mod4 F9 :TakeToWorkspace 9
Control Mod4 F10 :TakeToWorkspace 10
Control Mod4 F11 :TakeToWorkspace 11
Control Mod4 F12 :TakeToWorkspace 12

Print :Exec fbprintscreen
Super_L :Exec fbappselect

# Cyberpunk 2077 app menu
F1 :Exec /home/ronin/.local/bin/cyber-menu
````


### 1.3 menu (menu raiz)

**Arquivo:** `~/.fluxbox/menu`

````config
[begin] (Menu da área de trabalho)
   [exec] (◢ CYBER MENU) { /home/ronin/.local/bin/cyber-menu }
   [separator]
   [exec] (Terminal) { fbstartupnotify && xterm -ls }
   [exec] (Gerenciador de Arquivos) { fbstartupnotify && pcmanfm }
   [exec] (Navegador Web) { fbstartupnotify && fbliveapp firefox-esr }
   [exec] (Editor de Texto) { fbstartupnotify && mousepad }
   [exec] (Calculadora) { fbstartupnotify && galculator }
   [exec] (Gerenciador de Tarefas) { fbstartupnotify && lxtask }
   [exec] (Executar) { fbappselect }
   [separator]
   [workspaces] (Espaços de trabalho                ...)
   [submenu] (Resolução de tela         ...) {}
      [include] (~/.fluxbox/menu_resolution)
   [end]
   [submenu] (Layout do teclado           ...) {}
      [exec] (English) { fbsetkb us } </usr/share/icons/locolor/16x16/flags/flag_usa.png>
      [exec] (Português [Brasil]) { fbsetkb br } </usr/share/icons/locolor/16x16/flags/flag_brasil.png>
   [end]
   [exec] (Sair / Encerrar sessão) { fblogout }
[end]
````


### 1.4 overlay

**Arquivo:** `~/.fluxbox/overlay`

````config
! PCManFM manages the desktop background and icons.
background: none
````


### 1.5 windowmenu (menu de contexto das janelas)

**Arquivo:** `~/.fluxbox/windowmenu`

````config
[begin]
  [shade]
  [stick]
  [maximize]
  [iconify]
  [raise]
  [lower]
  [settitledialog]
  [sendto]
  [layer]
  [alpha]
  [extramenus]
  [separator]
  [close]
[end]
````


### 1.6 startup (inicialização da sessão)

**Arquivo:** `~/.fluxbox/startup`

````bash
#!/bin/sh
#set -x
#
# fluxbox startup-script:
#
# Lines starting with a '#' are ignored.

# --- start logging setup ---
LOGFILE="${HOME}/.fluxbox/startup.log"
mkdir -p "$(dirname "$LOGFILE")"
exec >"$LOGFILE" 2>&1
echo "[$(date '+%Y-%m-%d %H:%M:%S')] Fluxbox startup script started"
# --- end logging setup ---

# menu generation based on the current locale
fbmenu >${HOME}/.fluxbox/menu
"${HOME}/.local/bin/cyber-menu-sync"

# desktop file generation based on the current locale
fbdesktop

# Change your keymap:
[ -f "${HOME}/.Xmodmap" ] && xmodmap "${HOME}/.Xmodmap"

# merge xresource settings
xrdb -merge ~/.Xresources

# Setup keyboard layout from cmdline (one-time)
minios-setup-keyboard

# set keyboard layout
echo "$(setxkbmap -query | grep "layout" | awk '{print $2}')" >~/.fluxbox/kblayout
if [ -n "$(cat ~/.fluxbox/kblayout)" ]; then
    fbsetkb $(cat ~/.fluxbox/kblayout)
fi

# setup bookmarks for file manager

if [ "$(id -u)" -eq 0 ]; then
    gtk-bookmarks-update 2>/dev/null
fi

if [ "$(id -u)" -eq 0 ]; then
    # Share common directories with guest user. This is necessary
    # because some apps like chromium must be running under guest
    for dir in Desktop Documents Downloads Music Pictures Public Templates Videos; do
        if ! mountpoint ${HOME}/$dir >/dev/null 2>&1; then
            mount --bind /home/guest/$dir ${HOME}/$dir 2>/dev/null
        fi
    done
fi

# set background color and big wait mouse cursor
xsetroot -solid '#111111'
xsetroot -xcf "/usr/share/icons/breeze_cursors/cursors/watch" 37

# disable screen blanking
xset s off
xset -dpms

# preload desktop components to cache
(
    picom --help
    fluxbox --help
    xfce4-panel --help
) >/dev/null 2>&1

# Keep black screen for first second while the sound plays.
# This slows startup a little, but it is nicer effect.
SND="${HOME}/.local/share/sounds/cyberpunk/startup.wav"
SOUNDPID=
if [ -r $SND ]; then
    cat $SND >/dev/null # preload
    aplay $SND &
    sleep 1 &
    SOUNDPID=$!
fi

# The packaged authentication agents can restrict XDG autostart to other
# desktops. Start the first available agent in the Fluxbox session itself.
for agent in /usr/lib/policykit-1-gnome/polkit-gnome-authentication-agent-1 \
    /usr/libexec/polkit-gnome-authentication-agent-1 \
    /usr/libexec/polkit-mate-authentication-agent-1 \
    /usr/lib/mate-polkit/polkit-mate-authentication-agent-1 \
    /usr/libexec/xfce-polkit /usr/lib/xfce-polkit/xfce-polkit; do
    if [ -x "$agent" ]; then
        "$agent" &
        break
    fi
done

# Debian-local change:
#   - fbautostart has been added with a quick hack to check to see if it
#     exists. If it does, we'll start it up by default.
which fbautostart >/dev/null
if [ $? -eq 0 ]; then
    fbautostart &
fi

# gen screen resolutions to fluxbox menu
xrandr 2>/dev/null | fgrep x | fgrep . | sort -n | tr -s " " | cut -d " " -f 2 |
    sed -r "s:(.*):[exec] (\\1) {fbscreensize \\1}:" >~/.fluxbox/menu_resolution

# In all cases, wait for the sound sleeper.
# If startup took longer (sound completed already), no extra wait
if [ -n "$SOUNDPID" ]; then
    wait "$SOUNDPID"
fi

# If we are running inside virtual environment,
# switch to bigger screen size right away

# Function to check if running in a virtual environment
is_virtual() {
    grep -qEi "(VirtualBox|VMware|KVM|QEMU|Xen|microsoft corporation|Bochs)" /sys/class/dmi/id/product_name 2>/dev/null || grep -qEi "(Oracle|microsoft corporation|Bochs)" /sys/class/dmi/id/sys_vendor 2>/dev/null
}

# Function to check if guest utilities are installed and running
guest_utils_active() {
    pgrep -f 'vboxadd|vmtoolsd|qemu-ga|hv_utils' >/dev/null 2>&1 || [ -d /proc/xen ]
}

if is_virtual && ! guest_utils_active; then
    #    fbscreensize 1440x900 -n
    fbscreensize 1280x800 -n
fi

# start xfce4 panel in background
xfce4-panel --disable-wm-check --sm-client-disable &

# The panel reserves its own space through EWMH struts.

# Start the compositor and icon desktop only after Fluxbox owns this X screen.
# Neither depends on a wallpaper command, a panel window or the other's success.
# Bound the wait so a failed WM start cannot leave a persistent polling process.
(
    attempts=0
    until LC_ALL=C wmctrl -m 2>/dev/null | grep -qi '^Name: *Fluxbox'; do
        attempts=$((attempts + 1))
        if [ "$attempts" -ge 200 ]; then
            echo "Fluxbox did not become ready; skipping desktop components" >&2
            exit 1
        fi
        sleep 0.1
    done

    picom &
    volumeicon &
    exec pcmanfm --desktop
) &

# start keyboard layout switcher if available
case $(cat ~/.fluxbox/kblayout) in
us) ;;
us,us) echo "us" >~/.fluxbox/kblayout ;;
*)
    command -v fbxkb >/dev/null 2>&1 && fbxkb &
    ;;
esac

# start network manager applet if available
command -v nm-applet >/dev/null 2>&1 && nm-applet &

# Cyberpunk 2077 desktop widget
( sleep 2; "${HOME}/.local/bin/cyber-widget" >/dev/null 2>&1 ) &

# Cyberpunk 2077 power widget (reiniciar / desligar)
( sleep 3; "${HOME}/.local/bin/cyber-power-widget" >/dev/null 2>&1 ) &

# Cyberpunk 2077 OpenCode widget
( sleep 4; "${HOME}/.local/bin/opencode-widget" >/dev/null 2>&1 ) &

# Cyberpunk 2077 radio widget (rádio synthwave)
( sleep 5; "${HOME}/.local/bin/cyber-radio-widget" >/dev/null 2>&1 ) &

# Cyberpunk 2077: sons de eventos ao abrir janelas
"${HOME}/.local/bin/cyber-window-sounds" &

# And last but not least we start fluxbox.
echo "[$(date '+%Y-%m-%d %H:%M:%S')] Fluxbox startup script finished"

# Set QT themes
export QT_STYLE_OVERRIDE=gtk
export QT_QPA_PLATFORMTHEME=gtk2

exec fluxbox
````


### 1.7 Estilo do Fluxbox (theme.cfg)

**Arquivo:** `~/.fluxbox/styles/Cyberpunk2077/theme.cfg`

````ini
! ============================================================================
!  CYBERPUNK 2077  ::  Fluxbox Style
!  Night City palette: yellow #FCEE0A / cyan #00F0FF / magenta #FF2A6D
! ============================================================================

background: none

! ---------------------------------------------------------------- toolbar
toolbar.bevelWidth: 0
toolbar.borderWidth: 1
toolbar.borderColor: #00F0FF
toolbar.height: 24
toolbar.justify: center

toolbar: flat
toolbar.color: #0A0A0F
toolbar.colorTo: #0A0A0F

toolbar.clock: flat
toolbar.clock.justify: center
toolbar.clock.color: #0A0A0F
toolbar.clock.colorTo: #0A0A0F
toolbar.clock.textColor: #FCEE0A
toolbar.clock.font: Orbitron-9:bold

toolbar.workspace: flat
toolbar.workspace.justify: center
toolbar.workspace.color: #0A0A0F
toolbar.workspace.colorTo: #0A0A0F
toolbar.workspace.textColor: #00F0FF
toolbar.workspace.font: Rajdhani-9:bold

toolbar.button: flat
toolbar.button.color: #0A0A0F
toolbar.button.colorTo: #0A0A0F
toolbar.button.picColor: #FCEE0A
toolbar.button.pressed: flat
toolbar.button.pressed.color: #FCEE0A
toolbar.button.pressed.colorTo: #FCEE0A
toolbar.button.pressed.picColor: #0A0A0F

toolbar.iconbar.empty: flat
toolbar.iconbar.empty.color: #0A0A0F
toolbar.iconbar.empty.colorTo: #0A0A0F
toolbar.iconbar.borderWidth: 0
toolbar.iconbar.borderColor: #2A2A3A

toolbar.iconbar.focused: flat
toolbar.iconbar.focused.color: #FCEE0A
toolbar.iconbar.focused.colorTo: #FCEE0A
toolbar.iconbar.focused.textColor: #0A0A0F
toolbar.iconbar.focused.justify: center
toolbar.iconbar.focused.font: Rajdhani-9:bold

toolbar.iconbar.unfocused: flat
toolbar.iconbar.unfocused.color: #12121A
toolbar.iconbar.unfocused.colorTo: #12121A
toolbar.iconbar.unfocused.textColor: #00F0FF
toolbar.iconbar.unfocused.justify: center
toolbar.iconbar.unfocused.font: Rajdhani-9

! ---------------------------------------------------------------- menu
menu.bevelWidth: 0
menu.itemHeight: 20
menu.titleHeight: 24
menu.borderColor: #00F0FF
menu.borderWidth: 1
menu.bullet.position: right
menu.bullet: empty

menu.title: flat
menu.title.justify: center
menu.title.color: #FCEE0A
menu.title.colorTo: #FCEE0A
menu.title.textColor: #0A0A0F
menu.title.font: Orbitron-9:bold

menu.frame: flat
menu.frame.justify: left
menu.frame.color: #0A0A0F
menu.frame.colorTo: #0A0A0F
menu.frame.textColor: #E6E6F0
menu.frame.disableColor: #5A5A6A
menu.frame.font: Rajdhani-10

menu.hilite: flat
menu.hilite.color: #00F0FF
menu.hilite.colorTo: #00F0FF
menu.hilite.textColor: #0A0A0F
menu.hilite.font: Rajdhani-10:bold

! ---------------------------------------------------------------- windows
window.bevelWidth: 0
window.borderWidth: 1
window.borderColor: #00F0FF
window.justify: center
window.title.height: 24

window.title.focus: flat
window.title.focus.color: #FCEE0A
window.title.focus.colorTo: #FF9E00

window.title.unfocus: flat
window.title.unfocus.color: #12121A
window.title.unfocus.colorTo: #1E1E2A

window.label.focus: flat
window.label.focus.color: #FCEE0A
window.label.focus.colorTo: #FCEE0A
window.label.focus.textColor: #0A0A0F
window.label.focus.font: Rajdhani-10:bold

window.label.unfocus: flat
window.label.unfocus.color: #12121A
window.label.unfocus.colorTo: #12121A
window.label.unfocus.textColor: #00F0FF
window.label.unfocus.font: Rajdhani-10

window.button.focus: flat
window.button.focus.color: #FCEE0A
window.button.focus.colorTo: #FCEE0A
window.button.focus.picColor: #0A0A0F
window.button.focus.borderWidth: 0

window.button.unfocus: flat
window.button.unfocus.color: #12121A
window.button.unfocus.colorTo: #12121A
window.button.unfocus.picColor: #00F0FF
window.button.unfocus.borderWidth: 0

window.button.pressed: flat
window.button.pressed.color: #00F0FF
window.button.pressed.colorTo: #00F0FF
window.button.pressed.picColor: #0A0A0F
window.button.pressed.borderWidth: 0

window.close.pixmap: pixmaps/close.xpm
window.close.unfocus.pixmap: pixmaps/close_unfocus.xpm
window.iconify.pixmap: pixmaps/min.xpm
window.iconify.unfocus.pixmap: pixmaps/min_unfocus.xpm
window.maximize.pixmap: pixmaps/max.xpm
window.maximize.unfocus.pixmap: pixmaps/max_unfocus.xpm

window.handle.focus: flat
window.handle.focus.color: #FCEE0A
window.handle.focus.colorTo:
window.handle.unfocus: flat
window.handle.unfocus.color: #12121A
window.handle.unfocus.colorTo:
window.handleWidth: 2

window.grip.focus: flat
window.grip.focus.color: #00F0FF
window.grip.focus.colorTo:
window.grip.unfocus: flat
window.grip.unfocus.color: #12121A
window.grip.unfocus.colorTo:

! ---------------------------------------------------------------- slit
slit: flat
slit.color: #0A0A0F
slit.colorTo: #0A0A0F
slit.borderWidth: 1
slit.bevelWidth: 1
slit.borderColor: #00F0FF
````


### 1.8 Pixmaps dos botões da janela

**Arquivo:** `~/.fluxbox/styles/Cyberpunk2077/pixmaps/close.xpm`

````xpm
/* XPM */
static char * close_xpm[] = {
"16 16 2 1",
". c None",
"X c #FF2A6D",
"................",
"................",
"................",
"................",
"....XX.....XX...",
"....XXX...XX....",
".....XXX.XX.....",
"......XXXX......",
".......XXX......",
"......XXXXX.....",
".....XX..XXX....",
"....XX....XXX...",
"....X......X....",
"................",
"................",
"................"
};
````

**Arquivo:** `~/.fluxbox/styles/Cyberpunk2077/pixmaps/close_unfocus.xpm`

````xpm
/* XPM */
static char * close_unfocus_xpm[] = {
"16 16 2 1",
". c None",
"X c #7A2038",
"................",
"................",
"................",
"................",
"....XX.....XX...",
"....XXX...XX....",
".....XXX.XX.....",
"......XXXX......",
".......XXX......",
"......XXXXX.....",
".....XX..XXX....",
"....XX....XXX...",
"....X......X....",
"................",
"................",
"................"
};
````

**Arquivo:** `~/.fluxbox/styles/Cyberpunk2077/pixmaps/max.xpm`

````xpm
/* XPM */
static char * max_xpm[] = {
"16 16 2 1",
". c None",
"X c #00F0FF",
"................",
"................",
"................",
"................",
"....XXXXXXXX....",
"....XXXXXXXX....",
"....XX....XX....",
"....XX....XX....",
"....XX....XX....",
"....XX....XX....",
"....XXXXXXXX....",
"....XXXXXXXX....",
"................",
"................",
"................",
"................"
};
````

**Arquivo:** `~/.fluxbox/styles/Cyberpunk2077/pixmaps/max_unfocus.xpm`

````xpm
/* XPM */
static char * max_unfocus_xpm[] = {
"16 16 2 1",
". c None",
"X c #1E7A84",
"................",
"................",
"................",
"................",
"....XXXXXXXX....",
"....XXXXXXXX....",
"....XX....XX....",
"....XX....XX....",
"....XX....XX....",
"....XX....XX....",
"....XXXXXXXX....",
"....XXXXXXXX....",
"................",
"................",
"................",
"................"
};
````

**Arquivo:** `~/.fluxbox/styles/Cyberpunk2077/pixmaps/min.xpm`

````xpm
/* XPM */
static char * min_xpm[] = {
"16 16 2 1",
". c None",
"X c #FCEE0A",
"................",
"................",
"................",
"................",
"................",
"................",
"................",
"................",
"................",
"................",
"....XXXXXXXX....",
"....XXXXXXXX....",
"................",
"................",
"................",
"................"
};
````

**Arquivo:** `~/.fluxbox/styles/Cyberpunk2077/pixmaps/min_unfocus.xpm`

````xpm
/* XPM */
static char * min_unfocus_xpm[] = {
"16 16 2 1",
". c None",
"X c #7A7220",
"................",
"................",
"................",
"................",
"................",
"................",
"................",
"................",
"................",
"................",
"....XXXXXXXX....",
"....XXXXXXXX....",
"................",
"................",
"................",
"................"
};
````


## 2. Terminal


### 2.1 Xresources (xterm, cursor, Xft)

**Arquivo:** `~/.Xresources`

````config
! ============================================================================
!  CYBERPUNK 2077  ::  X resources (xterm, cursor, Xft)
! ============================================================================

! ---------------------------------------------------------------- xterm
XTerm*termName: xterm-256color
XTerm*background: #0A0A0F
XTerm*foreground: #E6E6F0
XTerm*cursorColor: #FCEE0A
XTerm*cursorBlink: true
XTerm*borderColor: #00F0FF
XTerm*scrollColor: #12121A
XTerm*highlightColor: #FCEE0A
XTerm*highlightTextColor: #0A0A0F
XTerm*visualBell: true
! Bell do xterm = som de erro do tema Cyberpunk 2077
XTerm*bellCommand: /home/ronin/.local/bin/cyber-sound error
XTerm*saveLines: 2000
XTerm*allowSendEvents: true
XTerm*sessionMgt: false
XTerm*scrollBar: true
XTerm*rightScrollBar: true
XTerm*eightBitInput: false
XTerm*faceName: Share Tech Mono: size=11
XTerm*renderFont: true
XTerm*boldMode: true
XTerm*activeIcon: true
XTerm*iconPixmap: /usr/share/icons/locolor/16x16/apps/xterm.xbm
XTerm*fullscreen: never
XTerm*selectToClipboard: true

! Cyberpunk 2077 palette
XTerm*color0: #12121A
XTerm*color8: #3A3A4A
XTerm*color1: #FF003C
XTerm*color9: #FF2A6D
XTerm*color2: #00FF9F
XTerm*color10: #5CFFC0
XTerm*color3: #FCEE0A
XTerm*color11: #FFF36B
XTerm*color4: #00B3FF
XTerm*color12: #66D9FF
XTerm*color5: #FF00A0
XTerm*color13: #FF66C4
XTerm*color6: #00F0FF
XTerm*color14: #8CF8FF
XTerm*color7: #E6E6F0
XTerm*color15: #FFFFFF

! ---------------------------------------------------------------- cursor
Xcursor.theme: NEURODANCE-CURSOR
Xcursor.size: 24

! ---------------------------------------------------------------- Xft
Xft.dpi: 96
Xft.antialias: true
Xft.hinting: true
Xft.hintstyle: hintlight
Xft.lcdfilter: lcddefault
Xft.rgba: rgb
````


### 2.2 kitty

**Arquivo:** `~/.config/kitty/kitty.conf`

````config
# ============================================================================
#  CYBERPUNK 2077  ::  kitty
#  Night City palette: yellow #FCEE0A / cyan #00F0FF / magenta #FF2A6D
# ============================================================================

font_family      Share Tech Mono
bold_font        Share Tech Mono
italic_font      Share Tech Mono
font_size        11.0

background       #0A0A0F
foreground       #E6E6F0
cursor           #FCEE0A
cursor_text_color #0A0A0F
cursor_blink_interval 0.6

selection_background #FCEE0A
selection_foreground #0A0A0F
url_color        #00F0FF

active_border_color   #FCEE0A
inactive_border_color #2A2A3A
bell_border_color     #FF003C

window_padding_width 6
tab_bar_edge    top
tab_bar_style   slant
tab_title_template " {index}: {title} "
active_tab_background   #FCEE0A
active_tab_foreground   #0A0A0F
active_tab_font_style   bold
inactive_tab_background #12121A
inactive_tab_foreground #00F0FF
inactive_tab_font_style normal
tab_bar_margin_color    #0A0A0F

# black / gray / silver / white
color0  #12121A
color8  #3A3A4A
color7  #E6E6F0
color15 #FFFFFF

# red
color1  #FF003C
color9  #FF2A6D

# green
color2  #00FF9F
color10 #5CFFC0

# yellow
color3  #FCEE0A
color11 #FFF36B

# blue
color4  #00B3FF
color12 #66D9FF

# purple / magenta
color5  #FF00A0
color13 #FF66C4

# teal / cyan
color6  #00F0FF
color14 #8CF8FF

# Cyberpunk extras
enable_audio_bell no
scrollback_lines 10000
````


## 3. GTK


### 3.1 GTK 2 (~/.gtkrc-2.0)

**Arquivo:** `~/.gtkrc-2.0`

````ini
# DO NOT EDIT! This file will be overwritten by LXAppearance.
# Use LXAppearance to apply per-user customizations.

gtk-theme-name="materia-cyberpunk-neon"
gtk-icon-theme-name="Cyberpunk"
gtk-font-name="Rajdhani 10"
gtk-cursor-theme-name="NEURODANCE-CURSOR"
gtk-cursor-theme-size=24
gtk-toolbar-style=GTK_TOOLBAR_ICONS
gtk-toolbar-icon-size=GTK_ICON_SIZE_LARGE_TOOLBAR
gtk-button-images=1
gtk-menu-images=1
gtk-enable-event-sounds=1
gtk-enable-input-feedback-sounds=1
gtk-xft-antialias=1
gtk-xft-hinting=1
gtk-xft-hintstyle="hintfull"
gtk-xft-rgba="rgb"
````


### 3.2 GTK 3 (settings.ini)

**Arquivo:** `~/.config/gtk-3.0/settings.ini`

````ini
[Settings]
gtk-theme-name=materia-cyberpunk-neon
gtk-icon-theme-name=Cyberpunk
gtk-font-name=Rajdhani 10
gtk-cursor-theme-name=NEURODANCE-CURSOR
gtk-cursor-theme-size=24
gtk-toolbar-style=GTK_TOOLBAR_ICONS
gtk-toolbar-icon-size=GTK_ICON_SIZE_LARGE_TOOLBAR
gtk-button-images=1
gtk-menu-images=1
gtk-enable-event-sounds=1
gtk-enable-input-feedback-sounds=1
gtk-xft-antialias=1
gtk-xft-hinting=1
gtk-xft-hintstyle=hintfull
gtk-xft-rgba=rgb
````


### 3.3 GTK 3 (gtk.css)

**Arquivo:** `~/.config/gtk-3.0/gtk.css`

````css
#pulseaudio-button > box > image {
    -gtk-icon-transform: scale(.5);
}
#xfce4-power-manager-plugin > box > image {
    -gtk-icon-transform: scale(.5);
}
````


## 4. Área de trabalho (PCManFM e Volumeicon)


### 4.1 desktop-items-0.conf (papel de parede e ícones)

**Arquivo:** `~/.config/pcmanfm/default/desktop-items-0.conf`

````ini
[*]
wallpaper_mode=crop
wallpaper_common=1
wallpaper=/home/ronin/.fluxbox/backgrounds/cyberpunk2077.png
desktop_bg=#0A0A0F
desktop_fg=#FCEE0A
desktop_shadow=#000000
desktop_font=Rajdhani 10
show_wm_menu=0
sort=mtime;ascending;
show_documents=0
show_trash=0
show_mounts=0
````


### 4.2 pcmanfm.conf

**Arquivo:** `~/.config/pcmanfm/default/pcmanfm.conf`

````ini
[config]
bm_open_method=0

[volume]
mount_on_startup=0
mount_removable=0
autorun=0

[ui]
always_show_tabs=0
max_tab_chars=32
win_width=640
win_height=480
splitter_pos=150
media_in_new_tab=0
desktop_folder_new_win=0
change_tab_on_drop=1
close_on_unmount=1
focus_previous=1
side_pane_mode=places
view_mode=list
show_hidden=0
sort=name;ascending;
toolbar=navigation;
show_statusbar=1
pathbar_mode_buttons=0
````


### 4.3 volumeicon

**Arquivo:** `~/.config/volumeicon/volumeicon`

````ini
[Alsa]
card=default
logarithmic_scale=false

[Notification]
show_notification=true
notification_type=0

[StatusIcon]
stepsize=5
onclick=xterm -e 'alsamixer'
theme=Default
use_panel_specific_icons=false
reverse_scroll_direction=false
lmb_slider=false
mmb_mute=false
use_horizontal_slider=true
show_sound_level=false
use_transparent_background=false

[Hotkeys]
up_enabled=true
down_enabled=true
mute_enabled=true
up=XF86AudioRaiseVolume
down=XF86AudioLowerVolume
mute=XF86AudioMute
````


## 5. Painel XFCE


### 5.1 xfce4-panel.xml

**Arquivo:** `~/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml`

````xml
<?xml version="1.1" encoding="UTF-8"?>

<channel name="xfce4-panel" version="1.0">
  <property name="configver" type="int" value="2"/>
  <property name="panels" type="array">
    <value type="int" value="1"/>
    <property name="dark-mode" type="bool" value="true"/>
    <property name="panel-1" type="empty">
      <property name="enter-opacity" type="uint" value="84"/>
      <property name="icon-size" type="uint" value="0"/>
      <property name="leave-opacity" type="uint" value="84"/>
      <property name="length" type="double" value="100"/>
      <property name="length-adjust" type="bool" value="true"/>
      <property name="plugin-ids" type="array">
        <value type="int" value="1"/>
        <value type="int" value="7"/>
        <value type="int" value="2"/>
        <value type="int" value="3"/>
        <value type="int" value="4"/>
        <value type="int" value="5"/>
        <value type="int" value="8"/>
        <value type="int" value="6"/>
        <value type="int" value="11"/>
        <value type="int" value="12"/>
      </property>
      <property name="position" type="string" value="p=8;x=640;y=774"/>
      <property name="position-locked" type="bool" value="true"/>
      <property name="size" type="uint" value="52"/>
    </property>
  </property>
  <property name="plugins" type="empty">
    <property name="plugin-1" type="string" value="launcher">
      <property name="disable-tooltips" type="bool" value="true"/>
      <property name="items" type="array">
        <value type="string" value="launcher.desktop"/>
      </property>
      <property name="show-label" type="bool" value="false"/>
    </property>
    <property name="plugin-2" type="string" value="tasklist">
      <property name="flat-buttons" type="bool" value="true"/>
      <property name="grouping" type="bool" value="false"/>
      <property name="show-handle" type="bool" value="false"/>
      <property name="show-labels" type="bool" value="false"/>
      <property name="show-tooltips" type="bool" value="false"/>
      <property name="show-wireframes" type="bool" value="false"/>
      <property name="sort-order" type="uint" value="4"/>
    </property>
    <property name="plugin-3" type="string" value="separator">
      <property name="expand" type="bool" value="true"/>
      <property name="style" type="uint" value="0"/>
    </property>
    <property name="plugin-4" type="string" value="pager">
      <property name="miniature-view" type="bool" value="true"/>
      <property name="rows" type="uint" value="2"/>
      <property name="wrap-workspaces" type="bool" value="false"/>
    </property>
    <property name="plugin-5" type="string" value="separator">
      <property name="style" type="uint" value="0"/>
    </property>
    <property name="plugin-6" type="string" value="systray">
      <property name="icon-size" type="int" value="22"/>
      <property name="known-legacy-items" type="array">
        <value type="string" value="ligação à rede wi-fi “anonymous -5g” ativa: anonymous -5g (65%)"/>
        <value type="string" value="ligação à rede wi-fi “anonymous -5g” ativa: anonymous -5g (63%)"/>
        <value type="string" value="ligação à rede wi-fi “anonymous -5g” ativa: anonymous -5g (68%)"/>
        <value type="string" value="ligação à rede wi-fi “anonymous -5g” ativa: anonymous -5g (66%)"/>
        <value type="string" value="polkit-mate-authentication-agent-1"/>
        <value type="string" value="sem ligação à rede"/>
        <value type="string" value="volumeicon"/>
        <value type="string" value="systrayicon"/>
      </property>
      <property name="single-row" type="bool" value="true"/>
      <property name="square-icons" type="bool" value="true"/>
      <property name="symbolic-icons" type="bool" value="false"/>
      <property name="known-items" type="array">
        <value type="string" value="discord_status_icon_1"/>
      </property>
    </property>
    <property name="plugin-7" type="string" value="separator">
      <property name="style" type="uint" value="0"/>
    </property>
    <property name="plugin-8" type="string" value="xkb">
      <property name="display-type" type="uint" value="2"/>
    </property>
    <property name="plugin-11" type="string" value="separator">
      <property name="style" type="uint" value="0"/>
    </property>
    <property name="plugin-12" type="string" value="clock">
      <property name="digital-layout" type="uint" value="3"/>
      <property name="digital-time-font" type="string" value="Sans 14"/>
      <property name="tooltip-format" type="string" value=""/>
    </property>
  </property>
</channel>
````


### 5.2 launcher.desktop

**Arquivo:** `~/.config/xfce4/panel/launcher-1/launcher.desktop`

````ini
[Desktop Entry]
Version=1.0
Type=Application
Name=CYBER MENU
Comment=Menu de aplicativos Cyberpunk 2077
Exec=/home/ronin/.local/bin/cyber-menu
Icon=cyber-menu
Path=
Terminal=false
StartupNotify=false
````


## 6. Scripts do tema

Scripts próprios que dão vida ao tema. Todos ficam em `~/.local/bin/` (ou no diretório indicado).


### 6.1 cyber-menu (menu de aplicativos estilo Cyberpunk)

**Arquivo:** `~/.local/bin/cyber-menu`

````python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CYBER MENU :: menu de aplicativos estilo Cyberpunk 2077.

Arquivo: ~/.local/bin/cyber-menu
Atalhos: F1 / Super+Espaço, item do menu do Fluxbox e launcher do painel.
Fecha com ESC.
"""

import fcntl
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
import unicodedata
from configparser import ConfigParser

import gi

gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, GdkPixbuf, GLib, Gtk, Pango  # noqa: E402

APP_ID = "cyber-menu"
LOCK_FILE = f"/tmp/{APP_ID}-{os.getuid()}.lock"
WALLPAPER = os.path.expanduser("~/.local/share/cyber-menu/menu_wallpaper.png")
HOME = os.path.expanduser("~")

YELLOW = "#fcee0a"
CYAN = "#00f0ff"
RED = "#ff003c"
GREEN = "#00ff9f"
DIM = "#5a6270"
TEXT = "#c8d0dc"

CATEGORIES = [
    ("ALL", "TODOS"),
    ("SISTEMA", "SISTEMA"),
    ("INTERNET", "INTERNET"),
    ("MÍDIA", "MÍDIA"),
    ("ESCRITÓRIO", "ESCRITÓRIO"),
    ("JOGOS", "JOGOS"),
    ("DEV", "DESENVOLVIMENTO"),
    ("OUTROS", "OUTROS"),
]

CAT_MAP = {
    "SISTEMA": {"System", "Settings", "Utility", "PackageManager", "HardwareSettings", "Security"},
    "INTERNET": {"Network", "WebBrowser", "Email", "Chat", "InstantMessaging", "Feed",
                 "FileTransfer", "RemoteAccess"},
    "MÍDIA": {"AudioVideo", "Audio", "Video", "Graphics", "Photography", "Player", "Recorder"},
    "ESCRITÓRIO": {"Office", "TextEditor", "Spreadsheet", "WordProcessor", "Calendar",
                   "ContactManagement"},
    "JOGOS": {"Game", "Amusement"},
    "DEV": {"Development", "IDE", "Debugger", "Profiling", "RevisionControl"},
}

MONTHS_PT = ["JAN", "FEV", "MAR", "ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"]
DAYS_PT = ["SEG", "TER", "QUA", "QUI", "SEX", "SÁB", "DOM"]

CSS = """
.backdrop {
    background-image: url("__WALLPAPER__");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}

.h1 {
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 26px;
}
.h2 {
    color: #00f0ff;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.clock {
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 22px;
}
.date {
    color: #8a93a3;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.rec {
    color: #ff003c;
    font-family: "Share Tech Mono";
    font-size: 9px;
}

.line-yellow { background-color: #fcee0a; min-height: 2px; }
.line-red    { background-color: #ff003c; min-height: 2px; }
.line-dim    { background-color: rgba(0, 240, 255, 0.22); min-height: 2px; }

.section {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 8px;
}

button.cat {
    background-color: transparent;
    background-image: none;
    border: 1px solid transparent;
    box-shadow: none;
    padding: 5px 8px;
    color: #c8d0dc;
    font-family: "Rajdhani";
    font-weight: 600;
    font-size: 13px;
}
button.cat:hover { color: #00f0ff; border-color: rgba(0, 240, 255, 0.35); }
button.cat.active {
    color: #05070a;
    background-color: #fcee0a;
    border-left: 4px solid #ff003c;
}
button.cat.active:hover { color: #05070a; }

entry.search {
    background-color: rgba(5, 7, 10, 0.82);
    border: 1px solid #00f0ff;
    border-left: 4px solid #ff003c;
    border-radius: 0;
    box-shadow: none;
    color: #fcee0a;
    font-family: "Share Tech Mono";
    font-size: 13px;
    padding: 7px 10px;
    caret-color: #fcee0a;
}
entry.search:focus { border-color: #fcee0a; }
.prompt {
    color: #ff003c;
    font-family: "Share Tech Mono";
    font-size: 16px;
}
.count {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 9px;
}

button.tile {
    background-color: rgba(8, 10, 16, 0.88);
    background-image: none;
    border: 1px solid #262d38;
    border-left: 3px solid #2a3140;
    border-radius: 0;
    box-shadow: none;
    padding: 5px 8px;
}
button.tile:hover {
    background-color: rgba(252, 238, 10, 0.10);
    border-color: #fcee0a;
    border-left-color: #ff003c;
}
button.tile:focus {
    background-color: rgba(0, 240, 255, 0.12);
    border-color: #00f0ff;
    border-left-color: #ff003c;
}
.tile .name {
    color: #e6e6f0;
    font-family: "Rajdhani";
    font-weight: bold;
    font-size: 12px;
}
button.tile:hover .name { color: #fcee0a; }
.tile .comment {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 7px;
}
.glyph { color: #00f0ff; font-size: 20px; }

scrolledwindow, viewport { background-color: transparent; }
scrollbar { background-color: transparent; }
scrollbar slider {
    background-color: #2a3140;
    border-radius: 0;
    min-width: 6px;
    min-height: 30px;
}
scrollbar slider:hover { background-color: #00f0ff; }

.footer .hint {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.footer .online {
    color: #00ff9f;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.sys {
    color: #8a93a3;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
button.quit {
    background-color: transparent;
    background-image: none;
    border: 1px solid #ff003c;
    border-radius: 0;
    box-shadow: none;
    color: #ff003c;
    font-family: "Rajdhani";
    font-weight: bold;
    font-size: 11px;
    padding: 4px;
}
button.quit:hover { background-color: #ff003c; color: #05070a; }
"""


# ----------------------------------------------------------------- utilidades
def normalize(text):
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    return text.casefold().strip()


def truthy(value):
    return (value or "").strip().lower() in ("1", "true", "yes")


def read_file(path):
    try:
        with open(path, "r") as fh:
            return fh.read().strip()
    except OSError:
        return ""


def markup(text, color=None):
    text = GLib.markup_escape_text(text)
    if color:
        return f'<span foreground="{color}">{text}</span>'
    return text


def parse_exec(line):
    try:
        tokens = shlex.split(line)
    except ValueError:
        return []
    out = []
    for tok in tokens:
        if tok == "%i":
            if out and out[-1] == "--icon":
                out.pop()
            continue
        if re.fullmatch(r"%[fFuUdDnNickvm]", tok):
            continue
        if tok == "%%":
            out.append("%")
            continue
        out.append(tok)
    return out


class AppEntry:
    __slots__ = ("name", "comment", "exec_args", "terminal", "icon", "category", "search")

    def __init__(self, name, comment, exec_args, terminal, icon, categories):
        self.name = name
        self.comment = comment
        self.exec_args = exec_args
        self.terminal = terminal
        self.icon = icon
        self.category = "OUTROS"
        for key, names in CAT_MAP.items():
            if any(c in names for c in categories):
                self.category = key
                break
        self.search = normalize(" ".join([name, comment, " ".join(categories)]))


def localized(section, key):
    for suffix in ("[pt_BR]", "[pt]", ""):
        val = section.get(key + suffix)
        if val:
            return val.strip()
    return ""


def parse_desktop(path):
    cp = ConfigParser(interpolation=None, strict=False)
    cp.optionxform = str
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            cp.read_file(fh, source=path)
    except Exception:  # noqa: BLE001
        return None
    if not cp.has_section("Desktop Entry"):
        return None
    sec = cp["Desktop Entry"]
    if (sec.get("Type") or "Application").strip() != "Application":
        return None
    if truthy(sec.get("NoDisplay")) or truthy(sec.get("Hidden")):
        return None
    name = localized(sec, "Name")
    exec_line = (sec.get("Exec") or "").strip()
    if not name or not exec_line:
        return None
    tryexec = (sec.get("TryExec") or "").strip()
    if tryexec and not (shutil.which(tryexec) or os.path.exists(tryexec)):
        return None
    args = parse_exec(exec_line)
    if not args:
        return None
    prog = args[0]
    if prog != "env" and not (shutil.which(prog) or os.path.exists(prog)):
        return None
    categories = [c.strip() for c in (sec.get("Categories") or "").split(";") if c.strip()]
    return AppEntry(
        name=name,
        comment=localized(sec, "Comment"),
        exec_args=args,
        terminal=truthy(sec.get("Terminal")),
        icon=(sec.get("Icon") or "").strip(),
        categories=categories,
    )


def scan_apps():
    dirs = [
        os.path.expanduser("~/.local/share/applications"),
        "/usr/local/share/applications",
        "/usr/share/applications",
    ]
    found = {}
    for folder in dirs:
        if not os.path.isdir(folder):
            continue
        for filename in sorted(os.listdir(folder)):
            if not filename.endswith(".desktop"):
                continue
            entry = parse_desktop(os.path.join(folder, filename))
            if entry is None:
                continue
            key = normalize(entry.name)
            if key not in found:  # primeiro diretório tem prioridade
                found[key] = entry
    return sorted(found.values(), key=lambda e: normalize(e.name))


class Metrics:
    def __init__(self):
        self._prev_idle = None
        self._prev_total = None

    def cpu_percent(self):
        try:
            vals = [int(v) for v in read_file("/proc/stat").splitlines()[0].split()[1:]]
        except (IndexError, ValueError):
            return 0.0
        idle = vals[3] + (vals[4] if len(vals) > 4 else 0)
        total = sum(vals)
        if self._prev_total is None:
            self._prev_idle, self._prev_total = idle, total
            return 0.0
        dtotal = total - self._prev_total
        didle = idle - self._prev_idle
        self._prev_idle, self._prev_total = idle, total
        return max(0.0, min(100.0, 100.0 * (dtotal - didle) / dtotal)) if dtotal else 0.0

    def ram_percent(self):
        info = {}
        for line in read_file("/proc/meminfo").splitlines():
            key, _, val = line.partition(":")
            info[key] = int(val.split()[0])
        total = info.get("MemTotal", 1)
        avail = info.get("MemAvailable", info.get("MemFree", 0))
        return (total - avail) / total * 100.0

    def battery(self):
        cap = read_file("/sys/class/power_supply/BAT0/capacity")
        if not cap:
            return None
        return int(cap), read_file("/sys/class/power_supply/BAT0/status")


# --------------------------------------------------------------------- menu
class CyberMenu:
    def __init__(self):
        self.apps = scan_apps()
        self.category = "ALL"
        self.cols = 5
        self.metrics = Metrics()

        self.win = Gtk.Window(title="CYBER MENU")
        self.win.set_decorated(False)
        self.win.set_skip_taskbar_hint(True)
        self.win.set_skip_pager_hint(True)
        self.win.set_keep_above(True)
        self.win.connect("destroy", Gtk.main_quit)
        self.win.connect("key-press-event", self._on_key)
        self.win.add_events(Gdk.EventMask.KEY_PRESS_MASK)

        self._load_css()
        self._build()
        self._refresh()
        GLib.timeout_add_seconds(1, self._tick)
        self._tick()

    # ------------------------------------------------------------------ CSS
    def _load_css(self):
        provider = Gtk.CssProvider()
        css = CSS.replace("__WALLPAPER__", f"file://{WALLPAPER}")
        provider.load_from_data(css.encode("utf-8"))
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(), provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

    # ------------------------------------------------------------------ UI
    def _label(self, text="", cls=None, markup_text=None):
        lbl = Gtk.Label()
        if markup_text is not None:
            lbl.set_markup(markup_text)
        else:
            lbl.set_text(text)
        lbl.set_xalign(0)
        if cls:
            lbl.get_style_context().add_class(cls)
        return lbl

    def _build(self):
        backdrop = Gtk.EventBox()
        backdrop.get_style_context().add_class("backdrop")
        self.win.add(backdrop)

        main = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        main.set_margin_top(18)
        main.set_margin_bottom(12)
        main.set_margin_start(20)
        main.set_margin_end(20)
        backdrop.add(main)

        # ---------------- cabeçalho
        header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        brand = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        brand.pack_start(self._label("▚ NIGHT CITY", "h1"), False, False, 0)
        brand.pack_start(
            self._label("TERMINAL DE APLICATIVOS // SUBNET 2077 // NIGHT CITY MUNICIPAL NET", "h2"),
            False, False, 0,
        )
        header.pack_start(brand, True, True, 0)

        right = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        right.set_valign(Gtk.Align.CENTER)
        self.lbl_clock = self._label("--:--:--", "clock")
        self.lbl_clock.set_xalign(1)
        self.lbl_date = self._label("", "date")
        self.lbl_date.set_xalign(1)
        right.pack_start(self.lbl_clock, False, False, 0)
        right.pack_start(self.lbl_date, False, False, 0)
        rec = self._label("● REC // NETWATCH", "rec")
        rec.set_xalign(1)
        right.pack_start(rec, False, False, 0)
        header.pack_end(right, False, False, 0)
        main.pack_start(header, False, False, 0)

        accent = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0)
        y = Gtk.Box()
        y.get_style_context().add_class("line-yellow")
        y.set_size_request(150, 2)
        r = Gtk.Box()
        r.get_style_context().add_class("line-red")
        r.set_size_request(36, 2)
        d = Gtk.Box()
        d.get_style_context().add_class("line-dim")
        d.set_hexpand(True)
        accent.pack_start(y, False, False, 0)
        accent.pack_start(r, False, False, 0)
        accent.pack_start(d, True, True, 0)
        main.pack_start(accent, False, False, 0)

        # ---------------- conteúdo
        content = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=14)
        content.set_vexpand(True)
        main.pack_start(content, True, True, 0)

        sidebar = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        sidebar.set_size_request(188, -1)
        sidebar.pack_start(self._label("FILTRO // SETOR", "section"), False, False, 0)
        self.cat_buttons = {}
        counts = {}
        for _key, _label in CATEGORIES:
            counts[_key] = 0
        for app in self.apps:
            counts[app.category] += 1
            counts["ALL"] += 1
        for key, label in CATEGORIES:
            if key != "ALL" and key != "OUTROS" and counts[key] == 0:
                continue
            btn = Gtk.Button(label=f"{label}  [{counts[key]}]")
            btn.get_style_context().add_class("cat")
            btn.connect("clicked", self._select_category, key)
            sidebar.pack_start(btn, False, False, 0)
            self.cat_buttons[key] = btn

        spacer = Gtk.Box()
        spacer.set_vexpand(True)
        sidebar.pack_start(spacer, False, False, 0)

        sidebar.pack_start(self._label("STATUS DO SISTEMA", "section"), False, False, 0)
        self.lbl_cpu = self._label(cls="sys")
        self.lbl_ram = self._label(cls="sys")
        self.lbl_bat = self._label(cls="sys")
        for lbl in (self.lbl_cpu, self.lbl_ram, self.lbl_bat):
            sidebar.pack_start(lbl, False, False, 0)

        quit_btn = Gtk.Button(label="SAIR  [ESC]")
        quit_btn.get_style_context().add_class("quit")
        quit_btn.connect("clicked", lambda *_: Gtk.main_quit())
        sidebar.pack_start(quit_btn, False, False, 0)
        content.pack_start(sidebar, False, False, 0)

        rightbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        rightbox.set_hexpand(True)
        content.pack_start(rightbox, True, True, 0)

        search_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        search_row.pack_start(self._label("▸", "prompt"), False, False, 0)
        self.entry = Gtk.Entry()
        self.entry.get_style_context().add_class("search")
        self.entry.set_placeholder_text("BUSCAR NO SISTEMA...")
        self.entry.set_hexpand(True)
        self.entry.connect("changed", lambda *_: self._refresh())
        self.entry.connect("activate", lambda *_: self._launch_first())
        search_row.pack_start(self.entry, True, True, 0)
        self.lbl_count = self._label("", "count")
        search_row.pack_end(self.lbl_count, False, False, 0)
        rightbox.pack_start(search_row, False, False, 0)

        self.scroll = Gtk.ScrolledWindow()
        self.scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        self.scroll.set_vexpand(True)
        self.grid = Gtk.Grid(column_spacing=5, row_spacing=5)
        self.grid.set_valign(Gtk.Align.START)
        self.grid.set_column_homogeneous(True)
        self.scroll.add(self.grid)
        rightbox.pack_start(self.scroll, True, True, 0)

        # ---------------- rodapé
        footer = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        hints = self._label(
            "↑↓ NAVEGAR   ENTER EXECUTAR   TAB ALTERNAR   ESC FECHAR", "hint"
        )
        hints.set_hexpand(True)
        footer.pack_start(hints, True, True, 0)
        footer.pack_end(self._label("● NETRUNNER ONLINE", "online"), False, False, 0)
        main.pack_start(footer, False, False, 0)

        self._sync_category_buttons()

    # ------------------------------------------------------------- interação
    def _on_key(self, _widget, event):
        key = event.keyval
        if key == Gdk.KEY_Escape:
            Gtk.main_quit()
            return True
        if key == Gdk.KEY_F and event.state & Gdk.ModifierType.CONTROL_MASK:
            self.entry.grab_focus()
            return True
        if key in (Gdk.KEY_Down, Gdk.KEY_Return, Gdk.KEY_KP_Enter) and self.entry.has_focus():
            if key == Gdk.KEY_Down:
                tiles = self.grid.get_children()
                if tiles:
                    tiles[0].grab_focus()
                return True
        return False

    def _select_category(self, _btn, key):
        self.category = key
        self._sync_category_buttons()
        self._refresh()

    def _sync_category_buttons(self):
        for key, btn in self.cat_buttons.items():
            ctx = btn.get_style_context()
            if key == self.category:
                ctx.add_class("active")
            else:
                ctx.remove_class("active")

    def _filtered(self):
        query = normalize(self.entry.get_text())
        tokens = query.split()
        out = []
        for app in self.apps:
            if self.category != "ALL" and app.category != self.category:
                continue
            if tokens and not all(tok in app.search for tok in tokens):
                continue
            out.append(app)
        return out

    def _refresh(self):
        for child in self.grid.get_children():
            child.destroy()
        entries = self._filtered()
        for i, app in enumerate(entries):
            tile = self._make_tile(app)
            self.grid.attach(tile, i % self.cols, i // self.cols, 1, 1)
        self.grid.show_all()
        self.lbl_count.set_text(f"{len(entries):02d} ITENS // {self.category}")

    # ---------------------------------------------------------------- widgets
    def _icon_widget(self, icon_name):
        size = 26
        theme = Gtk.IconTheme.get_default()
        if icon_name:
            if os.path.isabs(icon_name) and os.path.exists(icon_name):
                try:
                    pb = GdkPixbuf.Pixbuf.new_from_file_at_scale(icon_name, size, size, True)
                    return Gtk.Image.new_from_pixbuf(pb)
                except GLib.Error:
                    pass
            info = theme.lookup_icon(icon_name, size, Gtk.IconLookupFlags.FORCE_SIZE)
            if info:
                try:
                    return Gtk.Image.new_from_pixbuf(info.load_icon())
                except GLib.Error:
                    pass
        for fallback in ("application-x-executable", "exec", "system-run", "utilities-terminal"):
            info = theme.lookup_icon(fallback, size, Gtk.IconLookupFlags.FORCE_SIZE)
            if info:
                try:
                    return Gtk.Image.new_from_pixbuf(info.load_icon())
                except GLib.Error:
                    continue
        lbl = Gtk.Label(label="◈")
        lbl.get_style_context().add_class("glyph")
        return lbl

    def _make_tile(self, app):
        btn = Gtk.Button()
        btn.get_style_context().add_class("tile")
        btn.set_relief(Gtk.ReliefStyle.NONE)
        btn.set_hexpand(True)
        btn.connect("clicked", self._launch, app)
        btn.connect("enter-notify-event", lambda *_: False)

        row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        icon = self._icon_widget(app.icon)
        icon.set_valign(Gtk.Align.CENTER)
        row.pack_start(icon, False, False, 0)

        texts = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        texts.set_valign(Gtk.Align.CENTER)
        name = self._label(app.name, "name")
        name.set_ellipsize(Pango.EllipsizeMode.END)
        name.set_max_width_chars(20)
        texts.pack_start(name, False, False, 0)
        if app.comment:
            comment = self._label(app.comment, "comment")
            comment.set_ellipsize(Pango.EllipsizeMode.END)
            comment.set_max_width_chars(26)
            texts.pack_start(comment, False, False, 0)
        row.pack_start(texts, True, True, 0)
        btn.add(row)
        return btn

    # --------------------------------------------------------------- execução
    def _launch_first(self):
        entries = self._filtered()
        if entries:
            self._launch(None, entries[0])

    def _launch(self, _btn, app):
        args = list(app.exec_args)
        if app.terminal:
            args = ["xterm", "-e"] + args
        try:
            subprocess.Popen(
                args,
                cwd=HOME,
                start_new_session=True,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        except Exception as exc:  # noqa: BLE001
            dialog = Gtk.MessageDialog(
                transient_for=self.win,
                modal=True,
                message_type=Gtk.MessageType.ERROR,
                buttons=Gtk.ButtonsType.CLOSE,
                text=f"FALHA AO EXECUTAR {app.name}",
            )
            dialog.format_secondary_text(str(exc))
            dialog.run()
            dialog.destroy()
            return
        Gtk.main_quit()

    # ------------------------------------------------------------------ relógio
    def _tick(self):
        now = time.localtime()
        self.lbl_clock.set_text(time.strftime("%H:%M:%S", now))
        self.lbl_date.set_text(
            f"{DAYS_PT[now.tm_wday]} {now.tm_mday:02d} {MONTHS_PT[now.tm_mon - 1]} {now.tm_year}"
        )

        cpu = self.metrics.cpu_percent()
        ram = self.metrics.ram_percent()
        color_cpu = RED if cpu >= 85 else YELLOW
        color_ram = RED if ram >= 85 else YELLOW
        self.lbl_cpu.set_markup(f"CPU  {markup(f'{cpu:3.0f}%', color_cpu)}")
        self.lbl_ram.set_markup(f"RAM  {markup(f'{ram:3.0f}%', color_ram)}")

        batt = self.metrics.battery()
        if batt is None:
            self.lbl_bat.set_markup(markup("BAT  N/A", DIM))
        else:
            pct, status = batt
            if status == "Charging":
                arrow, color = "▲", GREEN
            elif status == "Full":
                arrow, color = "=", GREEN
            else:
                arrow = "▼"
                color = RED if pct < 20 else (YELLOW if pct < 40 else GREEN)
            self.lbl_bat.set_markup(f"BAT  {markup(f'{pct:3d}% {arrow}', color)}")
        return True

    def run(self):
        snapshot = os.environ.get("CYBER_MENU_SNAPSHOT")
        if snapshot:
            self._snapshot(snapshot)
            return
        self.win.show_all()
        self.win.fullscreen()
        self.entry.grab_focus()
        Gtk.main()

    def _snapshot(self, path):
        """Renderiza o menu fora da tela e salva um PNG (modo de teste)."""
        screen = Gdk.Screen.get_default()
        width, height = screen.get_width(), screen.get_height()
        off = Gtk.OffscreenWindow()
        off.set_default_size(width, height)
        child = self.win.get_child()
        self.win.remove(child)
        off.add(child)
        off.show_all()
        while Gtk.events_pending():
            Gtk.main_iteration()
        while Gtk.events_pending():
            Gtk.main_iteration()
        pixbuf = off.get_pixbuf()
        if pixbuf is None:
            raise SystemExit("snapshot falhou")
        pixbuf.savev(path, "png", [], [])
        print(path)


def main():
    lock = open(LOCK_FILE, "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return 0
    menu = CyberMenu()
    menu.run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
````


### 6.2 cyber-menu-sync (injeta o CYBER MENU no menu do Fluxbox)

**Arquivo:** `~/.local/bin/cyber-menu-sync`

````bash
#!/bin/sh
# Insere a entrada CYBER MENU no menu do Fluxbox (que é regenerado pelo fbmenu).
MENU="${HOME}/.fluxbox/menu"
[ -f "$MENU" ] || exit 0
if ! grep -q 'CYBER MENU' "$MENU"; then
    tmp="$(mktemp)"
    awk 'NR==1 {print; print "   [exec] (◢ CYBER MENU) { '"$HOME"'/.local/bin/cyber-menu }"; print "   [separator]"; next} {print}' \
        "$MENU" >"$tmp" && mv "$tmp" "$MENU"
fi
````


### 6.3 cyber-widget (widget de desktop: CPU, RAM, bateria, clima, relógio)

**Arquivo:** `~/.local/bin/cyber-widget`

````python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cyberpunk 2077 desktop widget para Fluxbox/X11.
Mostra CPU, RAM, bateria, previsão do tempo e relógio.

Arquivo: ~/.local/bin/cyber-widget
Autostart: ~/.fluxbox/startup
"""

import fcntl
import json
import os
import sys
import threading
import time
import urllib.request

import gi

gi.require_version("Gtk", "3.0")
from gi.repository import Gdk, GLib, Gtk  # noqa: E402

# ---------------------------------------------------------------- configuração
APP_ID = "cyber-widget"
LOCK_FILE = f"/tmp/{APP_ID}-{os.getuid()}.lock"

WEATHER_URL = "https://wttr.in/?format=j1"
WEATHER_INTERVAL = 900  # segundos (15 min)

MARGIN_X = 24  # distância da borda direita
MARGIN_Y = 24  # distância do topo

# Paleta Cyberpunk 2077
YELLOW = "#fcee0a"
CYAN = "#00f0ff"
RED = "#ff003c"
GREEN = "#00ff9f"
DIM = "#5a6270"
TEXT = "#c8d0dc"

CSS = """
window { background-color: transparent; }

.panel {
    background-color: rgba(5, 7, 10, 0.94);
    border: 2px solid #fcee0a;
    border-left: 5px solid #ff003c;
}

.header {
    background-color: #fcee0a;
    padding: 5px 10px 5px 8px;
}
.header .title {
    color: #05070a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 13px;
}
.header .badge {
    background-color: #05070a;
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 10px;
    padding: 1px 7px;
}

.subheader {
    background-color: #0d1117;
    border-bottom: 1px solid #1f2530;
    padding: 3px 10px;
}
.subheader .tag {
    color: #00f0ff;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.subheader .clock {
    color: #fcee0a;
    font-family: "Share Tech Mono";
    font-size: 10px;
}

.body { padding: 8px 10px 6px 10px; }

.metric-label {
    color: #00f0ff;
    font-family: "Rajdhani";
    font-weight: bold;
    font-size: 12px;
    min-width: 42px;
}
.metric-value {
    color: #fcee0a;
    font-family: "Share Tech Mono";
    font-size: 10px;
    min-width: 84px;
}

progressbar trough {
    min-height: 8px;
    border-radius: 0;
    background-color: #10151c;
    border: 1px solid #232a35;
}
progressbar progress { border-radius: 0; }
progressbar.cpu  progress { background-color: #00f0ff; }
progressbar.ram  progress { background-color: #fcee0a; }
progressbar.batt progress { background-color: #00ff9f; }
progressbar.batt.warn progress { background-color: #fcee0a; }
progressbar.batt.crit progress { background-color: #ff003c; }
progressbar.crit progress { background-color: #ff003c; }

.divider { margin: 4px 10px 2px 10px; }
.line-accent { background-color: #fcee0a; min-height: 2px; }
.line-dim { background-color: #232a35; min-height: 2px; }

.section-title {
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: bold;
    font-size: 9px;
}
.section-loc {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.weather-temp {
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 22px;
}
.weather-cond {
    color: #00f0ff;
    font-family: "Rajdhani";
    font-weight: 600;
    font-size: 13px;
}
.weather-meta {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 8px;
}
.weather-fc {
    color: #8a93a3;
    font-family: "Share Tech Mono";
    font-size: 9px;
}

.footer {
    background-color: #0d1117;
    border-top: 1px solid #1f2530;
    padding: 4px 10px 5px 10px;
}
.footer .left {
    color: #00ff9f;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.footer .right {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
"""


# ------------------------------------------------------------------- utilidades
def read_file(path):
    try:
        with open(path, "r") as fh:
            return fh.read().strip()
    except OSError:
        return ""


def markup(text, color=None):
    text = GLib.markup_escape_text(text)
    if color:
        return f'<span foreground="{color}">{text}</span>'
    return text


WMO = {
    113: ("☀", "Céu limpo"),
    116: ("⛅", "Parcialmente nublado"),
    119: ("☁", "Nublado"),
    122: ("☁", "Encoberto"),
    143: ("☁", "Névoa"),
    176: ("☂", "Chuva isolada"),
    179: ("❄", "Neve isolada"),
    182: ("☂", "Granizo isolado"),
    185: ("☂", "Garoa congelante"),
    200: ("⚡", "Trovoadas"),
    227: ("❄", "Neve soprada"),
    230: ("❄", "Nevasca"),
    248: ("☁", "Nevoeiro"),
    260: ("☁", "Nevoeiro congelante"),
    263: ("☂", "Garoa leve"),
    266: ("☂", "Garoa"),
    281: ("☂", "Garoa congelante"),
    284: ("☂", "Garoa congelante forte"),
    293: ("☂", "Chuva leve"),
    296: ("☂", "Chuva fraca"),
    299: ("☂", "Chuva moderada"),
    302: ("☂", "Chuva"),
    305: ("☂", "Chuva forte"),
    308: ("☂", "Chuva pesada"),
    311: ("☂", "Chuva congelante"),
    314: ("☂", "Chuva congelante forte"),
    317: ("☂", "Granizo leve"),
    320: ("☂", "Granizo"),
    323: ("❄", "Neve leve"),
    326: ("❄", "Neve"),
    329: ("❄", "Neve moderada"),
    332: ("❄", "Neve forte"),
    335: ("❄", "Neve pesada"),
    338: ("❄", "Nevasca"),
    350: ("☂", "Granizo de gelo"),
    353: ("☂", "Pancadas leves"),
    356: ("☂", "Pancadas de chuva"),
    359: ("☂", "Pancadas fortes"),
    362: ("☂", "Pancadas de granizo"),
    365: ("☂", "Pancadas de granizo"),
    368: ("❄", "Pancadas de neve"),
    371: ("❄", "Pancadas fortes de neve"),
    374: ("☂", "Pancadas de gelo"),
    377: ("☂", "Pancadas de gelo"),
    386: ("⚡", "Trovoada com chuva"),
    389: ("⚡", "Trovoada forte"),
    392: ("⚡", "Trovoada com neve"),
    395: ("❄", "Trovoada com neve forte"),
}


def wmo(code):
    try:
        return WMO.get(int(code), ("◈", "Tempo variável"))
    except (TypeError, ValueError):
        return ("◈", "Tempo variável")


# ------------------------------------------------------------------- métricas
class Metrics:
    def __init__(self):
        self._prev_idle = None
        self._prev_total = None

    def cpu_percent(self):
        line = read_file("/proc/stat").splitlines()[0]
        vals = [int(v) for v in line.split()[1:]]
        idle = vals[3] + (vals[4] if len(vals) > 4 else 0)
        total = sum(vals)
        if self._prev_total is None:
            self._prev_idle, self._prev_total = idle, total
            return 0.0
        dtotal = total - self._prev_total
        didle = idle - self._prev_idle
        self._prev_idle, self._prev_total = idle, total
        if dtotal <= 0:
            return 0.0
        return max(0.0, min(100.0, 100.0 * (dtotal - didle) / dtotal))

    def ram(self):
        info = {}
        for line in read_file("/proc/meminfo").splitlines():
            key, _, val = line.partition(":")
            info[key] = int(val.split()[0])
        total = info.get("MemTotal", 1)
        avail = info.get("MemAvailable", info.get("MemFree", 0))
        used = total - avail
        return used / total * 100.0, used / 1048576.0, total / 1048576.0

    def battery(self):
        cap = read_file("/sys/class/power_supply/BAT0/capacity")
        if not cap:
            return None
        status = read_file("/sys/class/power_supply/BAT0/status")
        return int(cap), status


# --------------------------------------------------------------------- widget
class CyberWidget:
    def __init__(self):
        self.metrics = Metrics()
        self.weather = None
        self.weather_error = False
        self._last_weather_fetch = 0.0

        self.win = Gtk.Window(title="Cyberpunk 2077 Widget")
        self.win.set_decorated(False)
        self.win.set_resizable(False)
        self.win.set_skip_taskbar_hint(True)
        self.win.set_skip_pager_hint(True)
        self.win.set_keep_below(True)
        self.win.set_accept_focus(False)
        self.win.stick()
        try:
            self.win.set_type_hint(Gdk.WindowTypeHint.DESKTOP)
        except Exception:
            pass

        screen = self.win.get_screen()
        visual = screen.get_rgba_visual()
        if visual and screen.is_composited():
            self.win.set_visual(visual)
            self.win.set_app_paintable(True)

        self._load_css()
        self._build()
        self.win.connect("destroy", Gtk.main_quit)
        self.win.add_events(Gdk.EventMask.BUTTON_PRESS_MASK)
        self.win.connect("button-press-event", self._on_click)
        self._build_menu()

    # ---------------------------------------------------------------- aparência
    def _load_css(self):
        provider = Gtk.CssProvider()
        provider.load_from_data(CSS.encode("utf-8"))
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(),
            provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
        )

    def _label(self, text="", cls=None, markup_text=None):
        lbl = Gtk.Label()
        if markup_text is not None:
            lbl.set_markup(markup_text)
        else:
            lbl.set_text(text)
        lbl.set_xalign(0)
        if cls:
            lbl.get_style_context().add_class(cls)
        return lbl

    def _bar(self, cls):
        bar = Gtk.ProgressBar()
        bar.set_show_text(False)
        bar.set_valign(Gtk.Align.CENTER)
        bar.get_style_context().add_class(cls)
        return bar

    def _build(self):
        panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        panel.get_style_context().add_class("panel")

        # Cabeçalho amarelo
        header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        header.get_style_context().add_class("header")
        title = self._label("▚ NIGHT CITY", "title")
        title.set_hexpand(True)
        badge = self._label("2077", "badge")
        header.pack_start(title, True, True, 0)
        header.pack_end(badge, False, False, 0)
        panel.pack_start(header, False, False, 0)

        # Subcabeçalho com relógio
        sub = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        sub.get_style_context().add_class("subheader")
        tag = self._label("NETRUNNER // DESKTOP FEED", "tag")
        tag.set_hexpand(True)
        self.lbl_clock = self._label("--:--:--", "clock")
        sub.pack_start(tag, True, True, 0)
        sub.pack_end(self.lbl_clock, False, False, 0)
        panel.pack_start(sub, False, False, 0)

        # Corpo
        body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        body.get_style_context().add_class("body")

        grid = Gtk.Grid(column_spacing=8, row_spacing=5)
        self.lbl_cpu = self._label(cls="metric-value")
        self.lbl_ram = self._label(cls="metric-value")
        self.lbl_batt = self._label(cls="metric-value")
        self.bar_cpu = self._bar("cpu")
        self.bar_ram = self._bar("ram")
        self.bar_batt = self._bar("batt")

        rows = [
            ("CPU", self.bar_cpu, self.lbl_cpu),
            ("RAM", self.bar_ram, self.lbl_ram),
            ("BATT", self.bar_batt, self.lbl_batt),
        ]
        for i, (name, bar, value) in enumerate(rows):
            grid.attach(self._label(name, "metric-label"), 0, i, 1, 1)
            grid.attach(bar, 1, i, 1, 1)
            grid.attach(value, 2, i, 1, 1)
        grid.get_child_at(1, 0).set_hexpand(True)
        grid.set_column_homogeneous(False)
        body.pack_start(grid, False, False, 0)

        # Divisor
        divider = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=2)
        divider.get_style_context().add_class("divider")
        accent = Gtk.Box()
        accent.get_style_context().add_class("line-accent")
        accent.set_size_request(42, 2)
        rest = Gtk.Box()
        rest.get_style_context().add_class("line-dim")
        rest.set_hexpand(True)
        divider.pack_start(accent, False, False, 0)
        divider.pack_start(rest, True, True, 0)
        body.pack_start(divider, False, False, 0)

        # Clima
        whead = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        wtitle = self._label("CLIMA", "section-title")
        wtitle.set_hexpand(True)
        self.lbl_wloc = self._label("--", "section-loc")
        whead.pack_start(wtitle, True, True, 0)
        whead.pack_end(self.lbl_wloc, False, False, 0)
        body.pack_start(whead, False, False, 0)

        wrow = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        self.lbl_wtemp = self._label("--°", "weather-temp")
        wcol = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.lbl_wcond = self._label("aguardando link...", "weather-cond")
        self.lbl_wmeta = self._label("", "weather-meta")
        wcol.pack_start(self.lbl_wcond, False, False, 0)
        wcol.pack_start(self.lbl_wmeta, False, False, 0)
        wrow.pack_start(self.lbl_wtemp, False, False, 0)
        wrow.pack_start(wcol, True, True, 0)
        body.pack_start(wrow, False, False, 0)

        self.lbl_wfc = self._label("HOJE -- │ AMANHÃ --", "weather-fc")
        body.pack_start(self.lbl_wfc, False, False, 0)

        panel.pack_start(body, False, False, 0)

        # Rodapé
        footer = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        footer.get_style_context().add_class("footer")
        left = self._label("● NETRUNNER ONLINE", "left")
        left.set_hexpand(True)
        right = self._label("X11 // FLUXBOX", "right")
        footer.pack_start(left, True, True, 0)
        footer.pack_end(right, False, False, 0)
        panel.pack_start(footer, False, False, 0)

        self.win.add(panel)

    # -------------------------------------------------------------------- menu
    def _build_menu(self):
        self.menu = Gtk.Menu()
        item_refresh = Gtk.MenuItem(label="Atualizar clima")
        item_refresh.connect("activate", lambda *_: self._refresh_weather_async())
        item_quit = Gtk.MenuItem(label="Sair")
        item_quit.connect("activate", lambda *_: Gtk.main_quit())
        self.menu.append(item_refresh)
        self.menu.append(Gtk.SeparatorMenuItem())
        self.menu.append(item_quit)
        self.menu.show_all()

    def _on_click(self, _widget, event):
        if event.button == 3:
            self.menu.popup_at_pointer(event)
        return False

    # ------------------------------------------------------------------- dados
    def _tick(self):
        self.lbl_clock.set_text(time.strftime("%H:%M:%S"))

        cpu = self.metrics.cpu_percent()
        self.bar_cpu.set_fraction(cpu / 100.0)
        self.lbl_cpu.set_markup(markup(f"{cpu:3.0f}%", RED if cpu >= 85 else YELLOW))
        self._crit_class(self.bar_cpu, cpu >= 85)

        ram, used, total = self.metrics.ram()
        self.bar_ram.set_fraction(ram / 100.0)
        self.lbl_ram.set_markup(
            markup(f"{ram:3.0f}% {used:.1f}/{total:.0f}G", RED if ram >= 85 else YELLOW)
        )
        self._crit_class(self.bar_ram, ram >= 85)

        batt = self.metrics.battery()
        if batt is None:
            self.bar_batt.set_fraction(0)
            self.lbl_batt.set_markup(markup("N/A", DIM))
        else:
            pct, status = batt
            self.bar_batt.set_fraction(pct / 100.0)
            if status == "Charging":
                arrow, color = "▲", GREEN
            elif status == "Full":
                arrow, color = "=", GREEN
            else:
                arrow = "▼"
                color = RED if pct < 20 else (YELLOW if pct < 40 else GREEN)
            self.lbl_batt.set_markup(markup(f"{pct:3d}% {arrow}", color))
            ctx = self.bar_batt.get_style_context()
            for cls in ("warn", "crit"):
                ctx.remove_class(cls)
            if pct < 20:
                ctx.add_class("crit")
            elif pct < 40:
                ctx.add_class("warn")

        return True

    @staticmethod
    def _crit_class(bar, critical):
        ctx = bar.get_style_context()
        if critical:
            ctx.add_class("crit")
        else:
            ctx.remove_class("crit")

    # ------------------------------------------------------------------- clima
    def _refresh_weather_async(self):
        threading.Thread(target=self._fetch_weather, daemon=True).start()

    def _fetch_weather(self):
        now = time.time()
        if now - self._last_weather_fetch < 60:
            return
        self._last_weather_fetch = now
        try:
            req = urllib.request.Request(WEATHER_URL, headers={"User-Agent": "curl/8.0"})
            with urllib.request.urlopen(req, timeout=25) as resp:
                data = json.load(resp)

            area = data["nearest_area"][0]
            loc = f"{area['areaName'][0]['value']} // {area['country'][0]['value']}"
            cur = data["current_condition"][0]
            glyph, desc = wmo(cur["weatherCode"])

            def day_summary(i):
                try:
                    day = data["weather"][i]
                except (IndexError, KeyError):
                    return "--"
                hour = day["hourly"][4] if day.get("hourly") else {}
                rain = hour.get("chanceofrain", "--")
                _, d = wmo(hour.get("weatherCode")) if hour else ("", "")
                return f"{day['mintempC']}°/{day['maxtempC']}° {d} {rain}%"

            self.weather = {
                "loc": loc.upper(),
                "temp": f"{cur['temp_C']}°C",
                "desc": f"{glyph} {desc}",
                "meta": (
                    f"VENTO {cur['windspeedKmph']} km/h · "
                    f"UMID {cur['humidity']}% · SENSAÇÃO {cur['FeelsLikeC']}°C"
                ),
                "today": day_summary(0),
                "tomorrow": day_summary(1),
                "ok": True,
            }
        except Exception as exc:  # noqa: BLE001
            self.weather_error = True
            self.weather = {"ok": False, "error": str(exc)}
        GLib.idle_add(self._apply_weather)

    def _apply_weather(self):
        if not self.weather:
            return False
        if self.weather.get("ok"):
            w = self.weather
            self.lbl_wloc.set_text(w["loc"])
            self.lbl_wtemp.set_markup(markup(w["temp"], YELLOW))
            self.lbl_wcond.set_markup(markup(w["desc"], CYAN))
            self.lbl_wmeta.set_text(w["meta"])
            self.lbl_wfc.set_markup(
                markup(f"HOJE {w['today']}  │  AMANHÃ {w['tomorrow']}", TEXT)
            )
        else:
            self.lbl_wcond.set_markup(markup("SEM LINK // [ERRO DE REDE]", RED))
        return False

    # -------------------------------------------------------------- posição
    def _place(self):
        screen = self.win.get_screen()
        geo = screen.get_monitor_geometry(screen.get_primary_monitor())
        w, _h = self.win.get_size()
        self.win.move(geo.x + geo.width - w - MARGIN_X, geo.y + MARGIN_Y)
        return False

    def run(self):
        self.win.show_all()
        GLib.idle_add(self._place)
        self._tick()
        GLib.timeout_add_seconds(1, self._tick)
        GLib.timeout_add_seconds(WEATHER_INTERVAL, self._refresh_weather_async)
        self._refresh_weather_async()
        Gtk.main()


def main():
    lock = open(LOCK_FILE, "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return 0  # já existe uma instância rodando
    app = CyberWidget()
    app.run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
````


### 6.4 cyber-power-widget (widget de energia: reiniciar / desligar)

**Arquivo:** `~/.local/bin/cyber-power-widget`

````python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cyberpunk 2077 :: widget de energia para Fluxbox/X11.
Botões de Reiniciar e Desligar com confirmação, no estilo do tema.

Arquivo: ~/.local/bin/cyber-power-widget
Autostart: ~/.fluxbox/startup
"""

import fcntl
import os
import subprocess
import sys

import gi

gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, GLib, Gtk  # noqa: E402

# ---------------------------------------------------------------- configuração
APP_ID = "cyber-power-widget"
LOCK_FILE = f"/tmp/{APP_ID}-{os.getuid()}.lock"

MARGIN_X = 24  # distância da borda esquerda
MARGIN_Y = 24  # distância do topo

# Comandos de energia (via systemd/logind + polkit da sessão).
REBOOT_CMD = ["systemctl", "reboot"]
POWEROFF_CMD = ["systemctl", "poweroff"]
SOUND_CMD = os.path.expanduser("~/.local/bin/cyber-sound")

# Paleta Cyberpunk 2077
YELLOW = "#fcee0a"
CYAN = "#00f0ff"
RED = "#ff003c"
MAGENTA = "#ff2a6d"
GREEN = "#00ff9f"

CSS = """
window { background-color: transparent; }

.panel {
    background-color: rgba(5, 7, 10, 0.94);
    border: 2px solid #fcee0a;
    border-left: 5px solid #00f0ff;
}

.header {
    background-color: #fcee0a;
    padding: 5px 10px 5px 8px;
}
.header .title {
    color: #05070a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 13px;
}
.header .badge {
    background-color: #05070a;
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 10px;
    padding: 1px 7px;
}

.subheader {
    background-color: #0d1117;
    border-bottom: 1px solid #1f2530;
    padding: 3px 10px;
}
.subheader .tag {
    color: #00f0ff;
    font-family: "Share Tech Mono";
    font-size: 9px;
}

.body { padding: 9px 10px 9px 10px; }

button.power {
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 11px;
    padding: 10px 14px;
    border-radius: 0;
    border: 2px solid;
    background-image: none;
    box-shadow: none;
    text-shadow: none;
    transition: none;
}
button.power.reboot {
    color: #00f0ff;
    border-color: #00f0ff;
    background-color: rgba(0, 240, 255, 0.08);
}
button.power.reboot:hover {
    background-color: #00f0ff;
    color: #05070a;
}
button.power.reboot:active {
    background-color: #8cf8ff;
    border-color: #8cf8ff;
}
button.power.shutdown {
    color: #ff2a6d;
    border-color: #ff2a6d;
    background-color: rgba(255, 42, 109, 0.08);
}
button.power.shutdown:hover {
    background-color: #ff2a6d;
    color: #05070a;
}
button.power.shutdown:active {
    background-color: #ff668c;
    border-color: #ff668c;
}

.footer {
    background-color: #0d1117;
    border-top: 1px solid #1f2530;
    padding: 4px 10px 5px 10px;
}
.footer .left {
    color: #00ff9f;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.footer .right {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 9px;
}

/* ------------------------------------------------ diálogo de confirmação */
.dialog-panel {
    background-color: rgba(5, 7, 10, 0.98);
    border: 2px solid #ff2a6d;
    border-left: 5px solid #fcee0a;
}
.dialog-header {
    background-color: #ff2a6d;
    padding: 5px 10px 5px 8px;
}
.dialog-header .title {
    color: #05070a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 12px;
}
.dialog-body { padding: 14px 16px 10px 16px; }
.dialog-question {
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 15px;
}
.dialog-sub {
    color: #8a93a3;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
button.dialog-btn {
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 10px;
    padding: 7px 16px;
    border-radius: 0;
    border: 2px solid;
    background-image: none;
    box-shadow: none;
    text-shadow: none;
}
button.dialog-btn.cancel {
    color: #00f0ff;
    border-color: #00f0ff;
    background-color: rgba(0, 240, 255, 0.08);
}
button.dialog-btn.cancel:hover {
    background-color: #00f0ff;
    color: #05070a;
}
button.dialog-btn.confirm {
    color: #ff2a6d;
    border-color: #ff2a6d;
    background-color: rgba(255, 42, 109, 0.08);
}
button.dialog-btn.confirm:hover {
    background-color: #ff2a6d;
    color: #05070a;
}
"""


# ------------------------------------------------------------------- utilidades
def _label(text="", cls=None):
    lbl = Gtk.Label(label=text)
    lbl.set_xalign(0)
    if cls:
        lbl.get_style_context().add_class(cls)
    return lbl


def _spawn(cmd):
    """Executa o comando de energia sem travar a interface."""
    try:
        subprocess.Popen(cmd, start_new_session=True)
        return None
    except OSError as exc:
        return str(exc)


# ------------------------------------------------------- diálogo de confirmação
class ConfirmDialog(Gtk.Window):
    """Janela de confirmação estilizada para ações destrutivas."""

    def __init__(self, question, subtitle, on_confirm):
        super().__init__(title="Confirmar")
        self._on_confirm = on_confirm

        self.set_decorated(False)
        self.set_resizable(False)
        self.set_skip_taskbar_hint(True)
        self.set_skip_pager_hint(True)
        self.set_keep_above(True)
        self.set_modal(True)
        self.set_position(Gtk.WindowPosition.CENTER)

        panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        panel.get_style_context().add_class("dialog-panel")

        # Cabeçalho
        header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        header.get_style_context().add_class("dialog-header")
        title = _label("▚ ALERTA DE SISTEMA", "title")
        header.pack_start(title, True, True, 0)
        panel.pack_start(header, False, False, 0)

        # Corpo
        body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        body.get_style_context().add_class("dialog-body")
        body.pack_start(_label(question, "dialog-question"), False, False, 0)
        body.pack_start(_label(subtitle, "dialog-sub"), False, False, 0)
        panel.pack_start(body, False, False, 0)

        # Botões
        buttons = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        buttons.get_style_context().add_class("body")
        cancel = Gtk.Button(label="CANCELAR")
        cancel.get_style_context().add_class("dialog-btn")
        cancel.get_style_context().add_class("cancel")
        confirm = Gtk.Button(label="CONFIRMAR")
        confirm.get_style_context().add_class("dialog-btn")
        confirm.get_style_context().add_class("confirm")
        cancel.connect("clicked", lambda *_: self.destroy())
        confirm.connect("clicked", self._confirmed)
        buttons.pack_end(confirm, False, False, 0)
        buttons.pack_end(cancel, False, False, 0)
        panel.pack_start(buttons, False, False, 0)

        self.add(panel)
        self.connect("key-press-event", self._on_key)
        self.connect("destroy", lambda *_: setattr(self, "closed", True))
        self.closed = False
        self.show_all()

    def _confirmed(self, *_):
        self.destroy()
        self._on_confirm()

    def _on_key(self, _widget, event):
        if event.keyval == Gdk.KEY_Escape:
            self.destroy()
            return True
        return False


# --------------------------------------------------------------------- widget
class CyberPowerWidget:
    def __init__(self):
        self.win = Gtk.Window(title="Cyberpunk 2077 Power")
        self.win.set_decorated(False)
        self.win.set_resizable(False)
        self.win.set_skip_taskbar_hint(True)
        self.win.set_skip_pager_hint(True)
        self.win.set_keep_below(True)
        self.win.set_accept_focus(False)
        self.win.stick()
        try:
            self.win.set_type_hint(Gdk.WindowTypeHint.DESKTOP)
        except Exception:
            pass

        screen = self.win.get_screen()
        visual = screen.get_rgba_visual()
        if visual and screen.is_composited():
            self.win.set_visual(visual)
            self.win.set_app_paintable(True)

        self._load_css()
        self._build()
        self.win.connect("destroy", Gtk.main_quit)

    # ---------------------------------------------------------------- aparência
    def _load_css(self):
        provider = Gtk.CssProvider()
        provider.load_from_data(CSS.encode("utf-8"))
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(),
            provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
        )

    def _build(self):
        panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        panel.get_style_context().add_class("panel")

        # Cabeçalho amarelo
        header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        header.get_style_context().add_class("header")
        title = _label("▚ SISTEMA", "title")
        title.set_hexpand(True)
        badge = _label("PWR", "badge")
        header.pack_start(title, True, True, 0)
        header.pack_end(badge, False, False, 0)
        panel.pack_start(header, False, False, 0)

        # Subcabeçalho
        sub = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        sub.get_style_context().add_class("subheader")
        tag = _label("NIGHT CITY // CONTROL NODE", "tag")
        sub.pack_start(tag, True, True, 0)
        panel.pack_start(sub, False, False, 0)

        # Corpo com os dois botões
        body = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        body.get_style_context().add_class("body")

        btn_reboot = Gtk.Button(label="REINICIAR")
        btn_reboot.get_style_context().add_class("power")
        btn_reboot.get_style_context().add_class("reboot")
        btn_reboot.connect("clicked", self._on_reboot)
        body.pack_start(btn_reboot, True, True, 0)

        btn_shutdown = Gtk.Button(label="DESLIGAR")
        btn_shutdown.get_style_context().add_class("power")
        btn_shutdown.get_style_context().add_class("shutdown")
        btn_shutdown.connect("clicked", self._on_shutdown)
        body.pack_start(btn_shutdown, True, True, 0)

        panel.pack_start(body, False, False, 0)

        # Rodapé
        footer = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        footer.get_style_context().add_class("footer")
        left = _label("● MAINFRAME ONLINE", "left")
        left.set_hexpand(True)
        right = _label("ENERGIA // X11", "right")
        footer.pack_start(left, True, True, 0)
        footer.pack_end(right, False, False, 0)
        panel.pack_start(footer, False, False, 0)

        self.win.add(panel)

    # ------------------------------------------------------------------ ações
    def _on_reboot(self, *_):
        ConfirmDialog(
            "REINICIAR O SISTEMA?",
            "A sessão será encerrada e a máquina irá reiniciar.",
            lambda: self._execute(REBOOT_CMD, "shutdown"),
        )

    def _on_shutdown(self, *_):
        ConfirmDialog(
            "DESLIGAR O SISTEMA?",
            "A sessão será encerrada e a máquina será desligada.",
            lambda: self._execute(POWEROFF_CMD, "shutdown"),
        )

    def _execute(self, cmd, sound=None):
        # Toca o som do tema antes de desligar/reiniciar (síncrono: some com a sessão).
        if sound:
            try:
                subprocess.run([SOUND_CMD, "--wait", sound], timeout=5)
            except (OSError, subprocess.TimeoutExpired):
                pass
        error = _spawn(cmd)
        if error:
            ConfirmDialog("FALHA AO EXECUTAR", error, lambda: None)

    # -------------------------------------------------------------- posição
    def _place(self):
        screen = self.win.get_screen()
        geo = screen.get_monitor_geometry(screen.get_primary_monitor())
        self.win.move(geo.x + MARGIN_X, geo.y + MARGIN_Y)
        return False

    def run(self):
        self.win.show_all()
        GLib.idle_add(self._place)
        Gtk.main()


def main():
    lock = open(LOCK_FILE, "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return 0  # já existe uma instância rodando
    app = CyberPowerWidget()
    app.run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
````


### 6.5 make_cyberpunk_wallpaper.py (gerador do wallpaper)

**Arquivo:** `~/.fluxbox/backgrounds/make_cyberpunk_wallpaper.py`

````python
#!/usr/bin/env python3
"""Gera um wallpaper Cyberpunk 2077-inspired em PNG puro (sem dependencias).

Paleta: amarelo #FCEE0A, ciano #00F0FF, magenta #FF2A6D, fundo quase preto.
"""
import math
import os
import random
import struct
import zlib

W, H = 1920, 1080
HZ = 660  # horizonte
random.seed(2077)

buf = bytearray(W * H * 3)


def fill_row(y, r, g, b):
    row = bytes((r, g, b)) * W
    buf[y * W * 3:(y + 1) * W * 3] = row


def put(x, y, r, g, b):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i] = r
        buf[i + 1] = g
        buf[i + 2] = b


def blend(x, y, r, g, b, a):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i] = int(buf[i] * (1 - a) + r * a)
        buf[i + 1] = int(buf[i + 1] * (1 - a) + g * a)
        buf[i + 2] = int(buf[i + 2] * (1 - a) + b * a)


def fill_rect(x0, y0, x1, y1, r, g, b):
    x0, x1 = max(0, x0), min(W, x1)
    y0, y1 = max(0, y0), min(H, y1)
    if x1 <= x0 or y1 <= y0:
        return
    row = bytes((r, g, b)) * (x1 - x0)
    n = len(row)
    for y in range(y0, y1):
        i = (y * W + x0) * 3
        buf[i:i + n] = row


def line(x0, y0, x1, y1, r, g, b, a=1.0):
    dx = abs(x1 - x0)
    sx = 1 if x0 < x1 else -1
    dy = -abs(y1 - y0)
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    while True:
        if a >= 1:
            put(x0, y0, r, g, b)
        else:
            blend(x0, y0, r, g, b, a)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


# ---------------------------------------------------------------- ceu
for y in range(HZ):
    t = y / HZ
    r = int(6 + 30 * t * t + 50 * max(0.0, t - 0.85) / 0.15)
    g = int(2 + 4 * t)
    b = int(12 + 30 * t * t + 40 * max(0.0, t - 0.85) / 0.15)
    glow = math.exp(-((y - (HZ - 45)) / 115.0) ** 2) * 0.55
    r = min(255, int(r + 250 * glow))
    g = min(255, int(g + 215 * glow))
    b = min(255, int(b + 10 * glow))
    fill_row(y, r, g, b)

# ---------------------------------------------------------------- sol synthwave
cx, cy, rad = 960, 545, 270
for y in range(cy - rad, cy + rad):
    dy = y - cy
    hw = int(math.sqrt(max(0, rad * rad - dy * dy)))
    t = (dy + rad) / (2 * rad)
    if t < 0.5:
        r, g, b = 252, 238, 10
    else:
        u = (t - 0.5) / 0.5
        r = 252
        g = int(238 * (1 - u) + 42 * u)
        b = int(10 * (1 - u) + 109 * u)
    if dy > 0 and (dy % 22) < (3 + dy // 30):
        continue
    for x in range(cx - hw, cx + hw):
        blend(x, y, r, g, b, 0.92)

# ---------------------------------------------------------------- skyline
x = -10
while x < W:
    bw = random.randint(30, 95)
    bh = random.randint(50, 240)
    if random.random() < 0.12:
        bh = random.randint(240, 330)
    y0 = HZ - bh
    fill_rect(x, y0, x + bw, HZ, 10, 7, 18)
    if random.random() < 0.25:
        ax = x + bw // 2
        ah = random.randint(20, 60)
        line(ax, y0, ax, y0 - ah, 60, 40, 80)
        put(ax, y0 - ah, 255, 40, 90)
    if random.random() < 0.5:
        c = random.choice([(0, 240, 255), (252, 238, 10), (255, 42, 109)])
        line(x + 2, y0, x + bw - 2, y0, *c, a=0.7)
    for wy in range(y0 + 10, HZ - 8, 12):
        for wx in range(x + 6, x + bw - 6, 9):
            if random.random() < 0.22:
                c = random.choices(
                    [(252, 238, 10), (0, 240, 255), (255, 42, 109), (255, 158, 0)],
                    [55, 25, 12, 8],
                )[0]
                dim = random.uniform(0.35, 1.0)
                fill_rect(wx, wy, wx + 3, wy + 5,
                          int(c[0] * dim), int(c[1] * dim), int(c[2] * dim))
    x += bw + random.randint(0, 8)

# ---------------------------------------------------------------- chao + grade
for y in range(HZ, H):
    t = (y - HZ) / (H - HZ)
    fill_row(y, int(8 * (1 - t) + 2), 2, int(10 * (1 - t) + 4))

for k in range(1, 22):
    t = (k / 22) ** 2.3
    y = HZ + int((H - HZ) * t)
    col = (255, 42, 109) if k % 2 == 0 else (0, 240, 255)
    line(0, y, W, y, *col, a=0.15 + 0.6 * (k / 22))

for i in range(-12, 13):
    xb = 960 + i * 110
    line(960, HZ, xb, H - 1, 0, 240, 255, a=0.28)

line(0, HZ, W, HZ, 252, 238, 10, a=0.9)

# ---------------------------------------------------------------- moldura HUD
m, L = 26, 90
for (cxx, cyy, sx, sy) in [(m, m, 1, 1), (W - m, m, -1, 1),
                          (m, H - m, 1, -1), (W - m, H - m, -1, -1)]:
    line(cxx, cyy, cxx + sx * L, cyy, 252, 238, 10, a=0.85)
    line(cxx, cyy, cxx, cyy + sy * L, 252, 238, 10, a=0.85)

line(m, m, W - m, m, 0, 240, 255, a=0.18)
line(m, H - m, W - m, H - m, 0, 240, 255, a=0.18)
line(m, m, m, H - m, 0, 240, 255, a=0.18)
line(W - m, m, W - m, H - m, 0, 240, 255, a=0.18)

for xx in range(200, W - 200, 120):
    line(xx, m, xx + 40, m, 0, 240, 255, a=0.5)
    line(xx, H - m, xx + 40, H - m, 0, 240, 255, a=0.5)

# ---------------------------------------------------------------- glitch
for _ in range(7):
    gy = random.randint(80, H - 120)
    gh = random.randint(6, 26)
    off = random.choice([-1, 1]) * random.randint(8, 48)
    for y in range(gy, gy + gh):
        row = buf[y * W * 3:(y + 1) * W * 3]
        shifted = bytearray(W * 3)
        if off >= 0:
            shifted[off * 3:] = row[:len(row) - off * 3]
        else:
            o = -off
            shifted[:len(row) - o * 3] = row[o * 3:]
        buf[y * W * 3:(y + 1) * W * 3] = shifted
    line(0, gy, W, gy, *random.choice([(0, 240, 255), (252, 238, 10)]), a=0.5)

# ---------------------------------------------------------------- scanlines
dark = bytes(int(v * 0.86) for v in range(256))
for y in range(1, H, 3):
    i = y * W * 3
    buf[i:i + W * 3] = buf[i:i + W * 3].translate(dark)

# ---------------------------------------------------------------- vinheta
def row_factor(y, factor):
    table = bytes(int(v * factor) for v in range(256))
    i = y * W * 3
    buf[i:i + W * 3] = buf[i:i + W * 3].translate(table)


for y in range(90):
    row_factor(y, 1 - 0.45 * (1 - y / 90))
for y in range(H - 140, H):
    row_factor(y, 1 - 0.5 * ((y - (H - 140)) / 140))

for xx in range(140):
    a = 0.45 * (1 - xx / 140)
    for y in range(H):
        blend(xx, y, 0, 0, 0, a)
        blend(W - 1 - xx, y, 0, 0, 0, a)

# ---------------------------------------------------------------- ruido
for _ in range(30000):
    xx = random.randrange(W)
    yy = random.randrange(H)
    i = (yy * W + xx) * 3
    d = random.randint(-6, 6)
    for c in range(3):
        v = buf[i + c] + d
        buf[i + c] = 0 if v < 0 else (255 if v > 255 else v)

# ---------------------------------------------------------------- PNG
raw = bytearray()
for y in range(H):
    raw.append(0)
    raw += buf[y * W * 3:(y + 1) * W * 3]


def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data +
            struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))


png = b"\x89PNG\r\n\x1a\n"
png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
png += chunk(b"IEND", b"")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cyberpunk2077.png")
with open(out, "wb") as fh:
    fh.write(png)
print("written", out, len(png), "bytes")
````


### 6.6 make_startup_sound.py (gerador do som de inicialização)

**Arquivo:** `~/.local/share/sounds/cyberpunk/make_startup_sound.py`

````python
#!/usr/bin/env python3
"""Gera o som de inicialização Cyberpunk 2077 (síntese pura em Python).

Estrutura: cliques de glitch -> drone grave -> sweep neon ascendente ->
stutter digital -> impacto de acorde (Am add9) com eco e cauda.

Saída: startup.wav (44.1 kHz, 16-bit, estéreo).
"""
import math
import os
import random
import struct
import wave

SR = 44100
DUR = 4.6
N = int(SR * DUR)
random.seed(2077)

TAU = 2 * math.pi


def clamp(x, lo=-1.0, hi=1.0):
    return lo if x < lo else hi if x > hi else x


# ------------------------------------------------------------------ osciladores
def sine(freq, t):
    return math.sin(TAU * freq * t)


def saw(freq, t):
    x = (freq * t) % 1.0
    return 2.0 * x - 1.0


def square(freq, t):
    return 1.0 if (freq * t) % 1.0 < 0.5 else -1.0


def exp_env(i, start, length, peak=1.0, attack=0.005):
    """Envelope ataque rápido + decaimento exponencial."""
    t = i / SR - start
    if t < 0 or t > length:
        return 0.0
    if t < attack:
        return peak * (t / attack)
    return peak * math.exp(-(t - attack) * 6.0 / max(0.001, length - attack))


def smooth_env(i, start, length, peak=1.0):
    """Envelope suave (seno) para drones e sweeps."""
    t = i / SR - start
    if t < 0 or t > length:
        return 0.0
    u = t / length
    return peak * math.sin(math.pi * u) ** 2


# ------------------------------------------------------------------ buffers
pre = [0.0] * N   # glitch, drone, sweep, stutter
tail = [0.0] * N  # acorde + eco


def add_pre(i, v):
    if 0 <= i < N:
        pre[i] += v


def add_tail(i, v):
    if 0 <= i < N:
        tail[i] += v


# ------------------------------------------------- glitch de abertura (0-0.4s)
for _ in range(9):
    t0 = random.uniform(0.0, 0.38)
    length = random.uniform(0.012, 0.035)
    freq = random.uniform(220, 900)
    amp = random.uniform(0.05, 0.12)
    for k in range(int(length * SR)):
        i = int(t0 * SR) + k
        t = k / SR
        env = amp * (1 - k / (length * SR))
        v = square(freq * (1 + 0.3 * math.sin(TAU * 40 * t)), t)
        add_pre(i, v * env + random.uniform(-0.02, 0.02) * env)

# ------------------------------------------------- drone grave (0.2-2.4s)
for i in range(int(0.2 * SR), int(2.5 * SR)):
    t = i / SR
    env = smooth_env(i, 0.2, 2.2, 0.30)
    add_pre(i, env * (sine(55.0, t) + 0.35 * sine(82.5, t) + 0.15 * sine(110.0, t)))

# ------------------------------------------------- sweep neon (0.5-2.15s)
for i in range(int(0.5 * SR), int(2.16 * SR)):
    t = i / SR - 0.5
    u = t / 1.65
    freq = 110.0 * (2.0 ** (3.0 * u))  # 110 -> 880 Hz
    freq *= 1 + 0.01 * math.sin(TAU * 6.0 * t)
    env = 0.14 * (u ** 1.6)
    add_pre(i, env * (0.6 * saw(freq, t) + 0.4 * saw(freq * 1.005, t)))

# ------------------------------------------------- riser de ruído (1.55-2.18s)
for i in range(int(1.55 * SR), int(2.18 * SR)):
    u = (i / SR - 1.55) / 0.63
    add_pre(i, random.uniform(-1, 1) * 0.10 * u * u)

# ------------------------------------------------- stutter digital (1.8-2.15s)
for n, (t0, f0) in enumerate([(1.80, 980), (1.90, 740), (1.97, 560), (2.02, 420), (2.06, 300)]):
    dur = 0.045 - n * 0.004
    for k in range(int(dur * SR)):
        i = int(t0 * SR) + k
        t = k / SR
        env = 0.11 * (1 - k / (dur * SR))
        add_pre(i, env * square(f0, t))

# ------------------------------------------------- impacto + acorde (2.2s)
HIT = 2.2
for i in range(int(HIT * SR), N):
    t = i / SR - HIT
    # thump sub
    f = 50.0 * math.exp(-t * 3.0) + 28.0
    add_tail(i, 0.42 * math.exp(-t * 4.0) * sine(f, t))
    # whoosh
    if t < 0.35:
        add_tail(i, 0.12 * (1 - t / 0.35) * random.uniform(-1, 1))
    # acorde Am add9 (A2, C4, E4, B4, E5) com leve detune
    for note, amp in [(110.0, 0.10), (261.63, 0.075), (329.63, 0.075),
                      (493.88, 0.05), (659.25, 0.035)]:
        env = math.exp(-t * 1.5)
        v = (0.55 * saw(note, t) + 0.25 * saw(note * 1.004, t)
             + 0.20 * square(note * 0.5, t))
        add_tail(i, amp * env * v)

# ------------------------------------------------- eco na cauda
DELAY = int(0.28 * SR)
echo = list(tail)
for tap in range(1, 4):
    g = 0.32 ** tap
    off = DELAY * tap
    for i in range(off, N):
        echo[i] += tail[i - off] * g
tail = echo

# ------------------------------------------------- mistura + estéreo
mix = [pre[i] + tail[i] for i in range(N)]

# fade final
FADE = int(0.45 * SR)
for k in range(FADE):
    i = N - FADE + k
    mix[i] *= 1 - k / FADE

# widening haas: direita atrasada ~9ms e levemente atenuada
HAAS = int(0.009 * SR)
left = [clamp(mix[i]) for i in range(N)]
right = [clamp(mix[i - HAAS] * 0.92) if i >= HAAS else 0.0 for i in range(N)]

# normaliza pelo pico
peak = max(max(abs(v) for v in left), max(abs(v) for v in right), 1e-6)
gain = 0.85 / peak
left = [clamp(v * gain) for v in left]
right = [clamp(v * gain) for v in right]

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "startup.wav")
with wave.open(out, "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    frames = bytearray()
    for i in range(N):
        frames += struct.pack("<hh", int(left[i] * 32767), int(right[i] * 32767))
    wf.writeframes(bytes(frames))
print(out)
````


## 7. Boot animation (Plymouth)

Animação de inicialização **e desligamento** exibida antes do Fluxbox (Plymouth). O mesmo tema cobre os modos `boot`, `shutdown` e `reboot` via `Plymouth.GetMode()`. Arquivos em `~/cyberpunk-plymouth-theme/`.


### 7.1 cyberpunk2077.plymouth (declaração do tema)

**Arquivo:** `~/cyberpunk-plymouth-theme/cyberpunk2077.plymouth`

````ini
[Plymouth Theme]
Name=Cyberpunk 2077
Description=Animacao de boot e desligamento inspirada em Cyberpunk 2077
ModuleName=script

[script]
ImageDir=/usr/share/plymouth/themes/cyberpunk2077
ScriptFile=/usr/share/plymouth/themes/cyberpunk2077/cyberpunk2077.script
````


### 7.2 cyberpunk2077.script (a animação)

**Arquivo:** `~/cyberpunk-plymouth-theme/cyberpunk2077.script`

````text
# ============================================================================
#  CYBERPUNK 2077 :: Plymouth theme (boot + shutdown)
#  Night City palette: yellow #FCEE0A / cyan #00F0FF / magenta #FF2A6D
#
#  Instalação: /usr/share/plymouth/themes/cyberpunk2077/
# ============================================================================

W = Window.GetWidth();
H = Window.GetHeight();

# ---------------------------------------------------------------- paleta 0..1
YE_R = 0.988; YE_G = 0.933; YE_B = 0.039;
CY_R = 0.000; CY_G = 0.941; CY_B = 1.000;
MG_R = 1.000; MG_G = 0.165; MG_B = 0.427;
TX_R = 0.784; TX_G = 0.816; TX_B = 0.863;
DM_R = 0.353; DM_G = 0.384; DM_B = 0.439;

# ------------------------------------------------- assets de cor (retângulos)
IMG_Y = Image("yellow.png");
IMG_C = Image("cyan.png");
IMG_M = Image("magenta.png");
IMG_T = Image("text.png");
IMG_D = Image("dim.png");

# ------------------------------------------------- modo: boot ou desligamento
mode = Plymouth.GetMode();
is_off = 0;
is_reboot = 0;
if (mode == "shutdown") is_off = 1;
if (mode == "reboot") { is_off = 1; is_reboot = 1; }

if (is_off) {
    A_R = MG_R; A_G = MG_G; A_B = MG_B;   # acento magenta
    S_R = YE_R; S_G = YE_G; S_B = YE_B;   # secundario amarelo
    A_IMG = IMG_M;
    S_IMG = IMG_Y;
} else {
    A_R = YE_R; A_G = YE_G; A_B = YE_B;   # acento amarelo
    S_R = CY_R; S_G = CY_G; S_B = CY_B;   # secundario ciano
    A_IMG = IMG_Y;
    S_IMG = IMG_C;
}

# ------------------------------------------------------------------- fundo
Window.SetBackgroundTopColor(0.010, 0.015, 0.025);
Window.SetBackgroundBottomColor(0.000, 0.000, 0.000);

# ------------------------------------------------------------ estado global
frame = 0;
boot_progress = 0;
last_pct = -1;
last_seg = -1;

# ============================================================================
#  utilidades de desenho
# ============================================================================
fun make_rect(img, w, h) {
    if (w < 1) w = 1;
    if (h < 1) h = 1;
    return Sprite(img.Scale(Math.Int(w), Math.Int(h)));
}

fun make_rect_op(img, w, h, op) {
    s = make_rect(img, w, h);
    s.SetOpacity(op);
    return s;
}

# ============================================================================
#  grade de fundo
# ============================================================================
grid_cols = 13;
i = 1;
while (i < grid_cols) {
    gline = make_rect_op(IMG_C, 1, H, 0.05);
    gline.SetX(W * i / grid_cols);
    gline.SetY(0);
    gline.SetZ(-20);
    i++;
}
grid_rows = 8;
j = 1;
while (j < grid_rows) {
    gline = make_rect_op(IMG_C, W, 1, 0.05);
    gline.SetX(0);
    gline.SetY(H * j / grid_rows);
    gline.SetZ(-20);
    j++;
}

# ============================================================================
#  molduras de canto
# ============================================================================
arm_h = H / 14;
arm_t = 3;

fun corner(x, y, sx, sy) {
    hx = x;
    if (sx < 0) hx = x - arm_h;
    hy = y;
    if (sy < 0) hy = y - arm_t;
    h = make_rect_op(A_IMG, arm_h, arm_t, 0.85);
    h.SetX(hx); h.SetY(hy); h.SetZ(5);

    vx = x;
    if (sx < 0) vx = x - arm_t;
    vy = y;
    if (sy < 0) vy = y - arm_h;
    v = make_rect_op(A_IMG, arm_t, arm_h, 0.85);
    v.SetX(vx); v.SetY(vy); v.SetZ(5);
}

m = H / 24;
corner(m, m, 1, 1);             # superior esquerdo
corner(W - m, m, -1, 1);        # superior direito
corner(m, H - m, 1, -1);        # inferior esquerdo
corner(W - m, H - m, -1, -1);   # inferior direito

# ============================================================================
#  textos fixos das bordas
# ============================================================================
tl_img = Image.Text("NIGHT CITY // MAINFRAME", CY_R, CY_G, CY_B, 0.9, "Mono 10");
tl = Sprite(tl_img);
tl.SetX(m + 6); tl.SetY(m + 4);

tr_img = Image.Text("v2.0.77", DM_R, DM_G, DM_B, 1, "Mono 10");
tr = Sprite(tr_img);
tr.SetX(W - m - 6 - tr_img.GetWidth()); tr.SetY(m + 4);

side_img = Image.Text("ARASAKA NETRUNNING DIVISION", DM_R, DM_G, DM_B, 0.8, "Mono 9").Rotate(Math.Pi / 2);
side = Sprite(side_img);
side.SetX(W - m - side_img.GetWidth() - 2);
side.SetY((H - side_img.GetHeight()) / 2);

bl_img = Image.Text(">_ ROOT ACCESS // ENCRYPTED CHANNEL", DM_R, DM_G, DM_B, 0.9, "Mono 9");
bl = Sprite(bl_img);
bl.SetX(m + 6); bl.SetY(H - m - bl_img.GetHeight() - 4);

br_img = Image.Text("[ SYSTEM 2077 ]", A_R, A_G, A_B, 0.9, "Mono 9");
br = Sprite(br_img);
br.SetX(W - m - 6 - br_img.GetWidth()); br.SetY(H - m - br_img.GetHeight() - 4);

# ============================================================================
#  bloco central: kicker + título + subtítulo
# ============================================================================
title_y = H * 0.24;

if (is_off) {
    if (is_reboot) {
        kicker_txt = "NETRUNNER INTERFACE // RECONNECT";
        title_txt  = "REBOOT";
        sub_txt    = "NIGHT CITY // REINICIANDO";
    } else {
        kicker_txt = "NETRUNNER INTERFACE // OFFLINE";
        title_txt  = "DISCONNECT";
        sub_txt    = "NIGHT CITY // ATE A PROXIMA";
    }
} else {
    kicker_txt = "NETRUNNER INTERFACE // NIGHT CITY";
    title_txt  = "CYBERPUNK";
    sub_txt    = "2 0 7 7";
}

kicker_img = Image.Text(kicker_txt, S_R, S_G, S_B, 0.95, "Mono 11");
kicker = Sprite(kicker_img);
kicker.SetX((W - kicker_img.GetWidth()) / 2);
kicker.SetY(title_y);

title_img = Image.Text(title_txt, A_R, A_G, A_B, 1, "Sans Bold 34");
title = Sprite(title_img);
title_x = (W - title_img.GetWidth()) / 2;
title.SetX(title_x);
title.SetY(title_y + kicker_img.GetHeight() + 4);

sub_img = Image.Text(sub_txt, S_R, S_G, S_B, 0.9, "Mono 18");
sub = Sprite(sub_img);
sub.SetX((W - sub_img.GetWidth()) / 2);
sub.SetY(title_y + kicker_img.GetHeight() + title_img.GetHeight() + 10);

line_w = W * 0.28;
accent_line = make_rect_op(A_IMG, line_w, 2, 0.9);
accent_line.SetX((W - line_w) / 2);
accent_line.SetY(title_y + kicker_img.GetHeight() + title_img.GetHeight() + sub_img.GetHeight() + 20);

# ============================================================================
#  barra de progresso
# ============================================================================
bar_w = W * 0.46;
bar_h = 12;
bar_x = (W - bar_w) / 2;
bar_y = H * 0.60;

bg_bar = make_rect_op(S_IMG, bar_w, bar_h, 0.12);
bg_bar.SetX(bar_x); bg_bar.SetY(bar_y); bg_bar.SetZ(2);

bar_top = make_rect_op(A_IMG, bar_w + 2, 1, 0.8);
bar_top.SetX(bar_x - 1); bar_top.SetY(bar_y - 1); bar_top.SetZ(3);
bar_bottom = make_rect_op(A_IMG, bar_w + 2, 1, 0.8);
bar_bottom.SetX(bar_x - 1); bar_bottom.SetY(bar_y + bar_h); bar_bottom.SetZ(3);
bar_left = make_rect_op(A_IMG, 1, bar_h, 0.8);
bar_left.SetX(bar_x - 1); bar_left.SetY(bar_y); bar_left.SetZ(3);
bar_right = make_rect_op(A_IMG, 1, bar_h, 0.8);
bar_right.SetX(bar_x + bar_w); bar_right.SetY(bar_y); bar_right.SetZ(3);

# segmentos internos
nseg = 40;
stride = (bar_w - 4) / nseg;
segments = [];
k = 0;
while (k < nseg) {
    s = make_rect(A_IMG, stride - 2, bar_h - 4);
    s.SetX(bar_x + 2 + k * stride);
    s.SetY(bar_y + 2);
    s.SetZ(4);
    s.SetOpacity(0.08);
    segments[k] = s;
    k++;
}

# percentual
pct_sprite = Sprite(Image.Text("0%", A_R, A_G, A_B, 1, "Mono 12"));
pct_sprite.SetX((W - pct_sprite.GetImage().GetWidth()) / 2);
pct_sprite.SetY(bar_y + bar_h + 6);

# ============================================================================
#  mensagem de status
# ============================================================================
if (is_off) {
    msg_sprite = Sprite(Image.Text("ENCERRANDO PROCESSOS...", TX_R, TX_G, TX_B, 0.9, "Mono 11"));
} else {
    msg_sprite = Sprite(Image.Text("INICIALIZANDO NIGHT CITY OS...", TX_R, TX_G, TX_B, 0.9, "Mono 11"));
}
msg_sprite.SetX((W - msg_sprite.GetImage().GetWidth()) / 2);
msg_sprite.SetY(H * 0.70);

fun set_message(text) {
    img = Image.Text(text, TX_R, TX_G, TX_B, 0.95, "Mono 11");
    msg_sprite.SetImage(img);
    msg_sprite.SetX((W - img.GetWidth()) / 2);
}

# ============================================================================
#  varredura CRT
# ============================================================================
if (is_off) {
    scan = make_rect_op(IMG_M, W, 2, 0.10);
} else {
    scan = make_rect_op(IMG_C, W, 2, 0.10);
}
scan.SetZ(10);

# ============================================================================
#  animação
# ============================================================================
fun refresh() {
    frame++;

    # varredura
    scan.SetY((frame * 7) % H);

    # glitch do título
    phase = frame % 71;
    if (phase < 3) {
        title.SetX(title_x + 4);
        title.SetOpacity(0.7);
    } else {
        if (phase < 6) {
            title.SetX(title_x - 3);
            title.SetOpacity(0.9);
        } else {
            title.SetX(title_x);
            title.SetOpacity(1);
        }
    }

    # pulso da linha de acento
    accent_line.SetOpacity(0.55 + 0.45 * Math.Abs(Math.Sin(frame / 18)));

    # progresso: boot usa o progresso real; desligamento drena em ciclo
    progress = boot_progress;
    if (is_off) progress = 1 - (frame % 500) / 500;

    seg = Math.Int(progress * nseg);
    if (seg != last_seg) {
        last_seg = seg;
        k = 0;
        while (k < nseg) {
            if (k < seg) segments[k].SetOpacity(1);
            else segments[k].SetOpacity(0.08);
            k++;
        }
    }

    pct = Math.Int(progress * 100 + 0.5);
    if (pct != last_pct) {
        last_pct = pct;
        pct_sprite.SetImage(Image.Text(pct + "%", A_R, A_G, A_B, 1, "Mono 12"));
        pct_sprite.SetX((W - pct_sprite.GetImage().GetWidth()) / 2);
    }
}

fun on_progress(time, progress) {
    boot_progress = Math.Clamp(progress, 0, 1);
}

Plymouth.SetMessageFunction(set_message);
Plymouth.SetBootProgressFunction(on_progress);
Plymouth.SetRefreshFunction(refresh);
````


### 7.3 Assets de cor (PNG)

São 5 PNGs RGBA 8×8 de cor sólida (`yellow`, `cyan`, `magenta`, `text`, `dim`), esticados em runtime com `Image.Scale`. Para recriá-los:

```python
import struct, zlib

def solid_png(path, rgba, size=8):
    w = h = size
    raw = b""
    for _ in range(h):
        raw += b"\x00" + bytes(rgba) * w
    def chunk(typ, data):
        c = struct.pack(">I", len(data)) + typ + data
        return c + struct.pack(">I", zlib.crc32(typ + data) & 0xffffffff)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    open(path, "wb").write(png)

cores = {
    "yellow.png":  (0xFC, 0xEE, 0x0A, 255),
    "cyan.png":    (0x00, 0xF0, 0xFF, 255),
    "magenta.png": (0xFF, 0x2A, 0x6D, 255),
    "text.png":    (0xC8, 0xD0, 0xDC, 255),
    "dim.png":     (0x5A, 0x62, 0x70, 255),
}
for nome, cor in cores.items():
    solid_png(nome, cor)
```

### 7.4 instalar.sh

**Arquivo:** `~/cyberpunk-plymouth-theme/instalar.sh`

````bash
#!/bin/bash
# ============================================================================
#  Instala o tema Plymouth Cyberpunk 2077 (boot + desligamento).
#  Uso:  ./instalar.sh        (pede a senha do sudo)
# ============================================================================
set -e
cd "$(dirname "$0")"

if [ "$(id -u)" -ne 0 ]; then
    exec sudo -- "$0" "$@"
fi

THEME_DIR=/usr/share/plymouth/themes/cyberpunk2077

# 1) Plymouth instalado?
if ! command -v plymouth >/dev/null 2>&1; then
    echo ">> Plymouth nao encontrado; instalando..."
    apt-get update
    apt-get install -y plymouth plymouth-themes
fi

# 2) Copia o tema
echo ">> Copiando tema para $THEME_DIR"
mkdir -p "$THEME_DIR"
install -m 644 cyberpunk2077.plymouth cyberpunk2077.script ./*.png "$THEME_DIR"/

# 3) Define como tema padrao e reconstroi o initramfs
echo ">> Definindo tema padrao..."
plymouth-set-default-theme -R cyberpunk2077

# 4) Garante 'splash' na linha de comando do kernel
if [ -f /etc/default/grub ]; then
    if grep -q '^GRUB_CMDLINE_LINUX_DEFAULT=' /etc/default/grub; then
        if ! grep -q 'splash' /etc/default/grub; then
            cp /etc/default/grub /etc/default/grub.bak-cyberpunk
            sed -i 's/^GRUB_CMDLINE_LINUX_DEFAULT="\(.*\)"/GRUB_CMDLINE_LINUX_DEFAULT="\1 splash"/' /etc/default/grub
            echo ">> 'splash' adicionado ao GRUB (backup: /etc/default/grub.bak-cyberpunk)"
        fi
    else
        echo 'GRUB_CMDLINE_LINUX_DEFAULT="quiet splash"' >> /etc/default/grub
    fi
    command -v update-grub >/dev/null 2>&1 && update-grub
fi

# 5) Reconstroi o initramfs (garante o tema no boot e no desligamento)
update-initramfs -u

echo
echo "Tema Cyberpunk 2077 instalado!"
echo "Reinicie para ver a animacao de boot e a de desligamento."
````


### 7.5 desinstalar.sh

**Arquivo:** `~/cyberpunk-plymouth-theme/desinstalar.sh`

````bash
#!/bin/bash
# ============================================================================
#  Remove o tema Plymouth Cyberpunk 2077 e volta ao tema padrao.
#  Uso:  ./desinstalar.sh     (pede a senha do sudo)
# ============================================================================
set -e
cd "$(dirname "$0")"

if [ "$(id -u)" -ne 0 ]; then
    exec sudo -- "$0" "$@"
fi

THEME_DIR=/usr/share/plymouth/themes/cyberpunk2077

echo ">> Voltando ao tema padrao 'spinner'..."
plymouth-set-default-theme -R spinner || plymouth-set-default-theme -R text

echo ">> Removendo $THEME_DIR"
rm -rf "$THEME_DIR"

echo ">> Reconstruindo initramfs..."
update-initramfs -u

echo "Tema removido. Reinicie para voltar ao visual original."
````


## 8. Recursos (binários e temas externos)

Estes itens não são texto e não podem ser embutidos neste documento; ficam nos caminhos abaixo e podem ser recriados/baixados conforme indicado.

| Recurso | Caminho | Como recuperar |
|---|---|---|
| Wallpaper | `~/.fluxbox/backgrounds/cyberpunk2077.png` | Rodar `python3 ~/.fluxbox/backgrounds/make_cyberpunk_wallpaper.py` |
| Som de startup | `~/.local/share/sounds/cyberpunk/startup.wav` | Rodar `python3 ~/.local/share/sounds/cyberpunk/make_startup_sound.py` |
| Sons de evento | `~/.local/share/sounds/cyberpunk/{window-open,files-open,terminal-open,shutdown,error*}.wav` | Rodar `python3 ~/.local/share/sounds/cyberpunk/make_event_sounds.py` |
| Tema GTK | `~/.themes/materia-cyberpunk-neon/` | Tema Materia Cyberpunk Neon (GTK 2/3/4 + metacity/xfwm4) |
| Ícones | `~/.icons/Cyberpunk/` | Tema de ícones "Cyberpunk" (Adrien5902) |
| Cursor | `~/.icons/NEURODANCE-CURSOR/` | Tema NEURODANCE-CURSOR |
| Fontes | sistema | `Orbitron`, `Rajdhani`, `Share Tech Mono` |

## 9. Sessão gráfica


### 8.1 xinitrc

**Arquivo:** `~/.xinitrc`

````bash
xrdb -merge "$HOME/.Xresources" 2>/dev/null
startfluxbox
````


### 8.2 restaurar-gui.sh

**Arquivo:** `~/restaurar-gui.sh`

````bash
#!/bin/sh
# ============================================================================
#  Restaura a sessao grafica do MiniOS (Fluxbox) com o tema Cyberpunk 2077.
#  Execute no console (tty):  ./restaurar-gui.sh
#  Pede a senha do sudo.
# ============================================================================
sudo systemctl restart xorg
````


## 10. Como restaurar o tema

1. **Copie os arquivos de configuração** deste documento de volta para os
   caminhos indicados em cada seção (mantendo a estrutura de diretórios).
2. **Dê permissão de execução** aos scripts:
   ```bash
   chmod +x ~/.local/bin/cyber-menu ~/.local/bin/cyber-menu-sync \
            ~/.local/bin/cyber-widget ~/.local/bin/cyber-power-widget \
            ~/.local/bin/opencode-widget ~/.local/bin/cyber-sound \
            ~/.local/bin/cyber-window-sounds
   chmod +x ~/.fluxbox/backgrounds/make_cyberpunk_wallpaper.py
   chmod +x ~/.local/share/sounds/cyberpunk/make_startup_sound.py
   chmod +x ~/.local/share/sounds/cyberpunk/make_event_sounds.py
   chmod +x ~/restaurar-gui.sh
   ```
3. **Recrie o wallpaper e os sons** (caso os binários não estejam disponíveis):
   ```bash
   python3 ~/.fluxbox/backgrounds/make_cyberpunk_wallpaper.py
   python3 ~/.local/share/sounds/cyberpunk/make_startup_sound.py
   python3 ~/.local/share/sounds/cyberpunk/make_event_sounds.py
   ```
4. **Garanta os temas externos** em `~/.themes/materia-cyberpunk-neon`,
   `~/.icons/Cyberpunk` e `~/.icons/NEURODANCE-CURSOR`, e as fontes
   Orbitron, Rajdhani e Share Tech Mono.
5. **(Opcional) Instale a boot animation** do Plymouth:
   ```bash
   cd ~/cyberpunk-plymouth-theme && ./instalar.sh
   ```
6. **Reinicie a sessão gráfica**:
   ```bash
   ./restaurar-gui.sh      # ou: systemctl restart xorg
   ```
   Ou, dentro do Fluxbox: `Fluxbox menu → Sair / Encerrar sessão`.

### Atalhos principais

| Atalho | Ação |
|---|---|
| `F1` / `Super` | Abre o CYBER MENU |
| `Alt+F1` | Terminal (xterm) |
| `Alt+F2` | Executar aplicativo |
| `Alt+Tab` | Alternar janelas |
| `Ctrl+Alt+←/→` | Espaço de trabalho anterior/próximo |
| `Ctrl+F1..F12` | Ir para o espaço de trabalho N |
| `Alt+F4` | Fechar janela |
| `Alt+F11` | Tela cheia |
| `Ctrl+Alt+Del` | Sair do Fluxbox |

---

## 11. Ícones da barra de tarefas (wifi e volume)

Os ícones de **wifi** (applet `nm-applet`) e de **volume** (`volumeicon`) da
área de notificação do painel XFCE foram substituídos por ícones SVG no
estilo Cyberpunk 2077. O tema de ícones ativo é o `Cyberpunk`
(`~/.icons/Cyberpunk`), que antes só possuía ícones de volume em PNG.

### 11.1 Paleta

| Cor | Hex | Uso |
|---|---|---|
| Amarelo | `#fcee0a` | cor principal (barras do wifi, alto-falante, ondas) |
| Ciano | `#00f0ff` | acento técnico (topo das barras, scanline, cadeado, "X" de mudo) |
| Vermelho | `#ff003c` | camada de glitch/sombra deslocada |
| Oliva escuro | `#3a3608` | partes inativas (sinal fraco / sem conexão) |

O wifi é desenhado como **quatro barras inclinadas** (estilo sinal de celular):
`nm-signal-0` não acende nenhuma, `25` acende 1, `50` acende 2, `75` acende 3
e `100` acende as 4. O volume usa alto-falante + ondas (0 a 3 ondas) e um "X"
ciano quando mudo.

Para trocar a paleta, basta editar as constantes `PRIMARY`, `ACCENT`,
`GLITCH` e `DARK` no topo dos scripts da seção 11.5 e executá-los novamente.

### 11.2 Onde ficam

```text
~/.icons/Cyberpunk/
├── index.theme
├── scalable/
│   ├── actions/          # ícones originais do tema (PNG de volume, agora sem uso)
│   └── status/           # ícones novos: wifi + volume (SVG)
└── scripts/
    ├── gen_wifi_icons.py
    └── gen_volume_icons.py
```

### 11.3 index.theme

```ini
[Icon Theme]
Name=Cyberpunk
Comment=Made by Adrien5902
Inherits=elementary-minios,hicolor

Directories=scalable/mimetypes,scalable/places,scalable/actions,scalable/status

[scalable/mimetypes]
Size=22
Scale=1
Type=Scalable
Context=MimeTypes

[scalable/places]
Size=22
Scale=1
Type=Scalable
Context=Places

[scalable/actions]
Size=22
Scale=1
Type=Scalable
Context=Actions

[scalable/status]
Size=22
Scale=1
Type=Scalable
Context=Status
```

> **Importante:** sem os campos `Size`/`Type` por diretório, o GTK ignora
> os ícones escaláveis do tema e cai no tema herdado (era o que acontecia
> com o ícone de volume, que vinha do `elementary-minios`).

### 11.4 Ícones gerados

**Wifi/rede (28 arquivos):**

- `nm-signal-0.svg`, `nm-signal-00.svg`, `nm-signal-25.svg`,
  `nm-signal-50.svg`, `nm-signal-75.svg`, `nm-signal-100.svg`
- `nm-signal-{0,00,25,50,75,100}-secure.svg`
- `network-wireless-signal-{none,weak,ok,good,excellent}.svg`
- `network-wireless-signal-{none,weak,ok,good,excellent}-secure.svg`
- `network-wireless.svg`, `network-wireless-connected.svg`,
  `network-wireless-acquiring.svg`, `network-wireless-offline.svg`,
  `network-wireless-encrypted.svg`, `nm-no-connection.svg`

**Volume (4 arquivos):**

- `audio-volume-muted.svg`, `audio-volume-low.svg`,
  `audio-volume-medium.svg`, `audio-volume-high.svg`

### 11.5 Scripts geradores

#### gen_wifi_icons.py

```python
#!/usr/bin/env python3
"""Generate Cyberpunk-style wifi/network SVG icons for ~/.icons/Cyberpunk."""
import os

OUT = os.path.expanduser("~/.icons/Cyberpunk/scalable/status")
os.makedirs(OUT, exist_ok=True)

PRIMARY = "#fcee0a"   # Cyberpunk 2077 classic yellow
ACCENT = "#00f0ff"    # Cyberpunk 2077 cyan (tech accent)
GLITCH = "#ff003c"    # Cyberpunk 2077 red (glitch/shadow layer)
DARK = "#3a3608"      # dim / inactive (dark olive)

# Four sheared signal bars, from short to tall.
BAR_X = [8, 22, 36, 50]
BAR_W = 9
BAR_H = [14, 25, 36, 47]
SHEAR = 4
BASE_Y = 55


def _bar(x, h, color, cap=None):
    """Sheared bar with its bottom at BASE_Y."""
    y0 = BASE_Y - h
    body = (
        f'<polygon points="{x},{BASE_Y} {x + BAR_W},{BASE_Y} '
        f'{x + BAR_W + SHEAR},{y0} {x + SHEAR},{y0}" fill="{color}"/>'
    )
    if cap:
        cap_h = 5
        body += (
            f'<polygon points="{x + SHEAR},{y0} '
            f'{x + BAR_W + SHEAR},{y0} '
            f'{x + BAR_W + SHEAR - 2},{y0 + cap_h} '
            f'{x + SHEAR - 2},{y0 + cap_h}" fill="{cap}"/>'
        )
    return body


def wifi(level, secure=False):
    """level: 0-4 bars lit (0 = none, 4 = excellent)."""
    parts = []
    # red glitch shadow layer, offset
    parts.append('<g transform="translate(-2,2)" opacity="0.6">')
    for i, x in enumerate(BAR_X):
        if i < level:
            parts.append(_bar(x, BAR_H[i], GLITCH))
    parts.append("</g>")
    # main layer
    for i, x in enumerate(BAR_X):
        if i < level:
            parts.append(_bar(x, BAR_H[i], PRIMARY, cap=ACCENT))
        else:
            parts.append(_bar(x, BAR_H[i], DARK))
    # thin cyan scanline across the bars
    parts.append(
        f'<polygon points="2,{BASE_Y - 4} 62,{BASE_Y - 12} '
        f'62,{BASE_Y - 10} 2,{BASE_Y - 2}" fill="{ACCENT}" opacity="0.45"/>'
    )
    if secure:
        # small lock chip in the corner
        parts.append(
            f'<g><rect x="44" y="4" width="16" height="14" rx="2" '
            f'fill="{ACCENT}"/><path d="M 48,4 v -3 a 4,4 0 0 1 8,0 v 3" '
            f'fill="none" stroke="{ACCENT}" stroke-width="3"/>'
            f'<rect x="50" y="9" width="4" height="5" fill="#0a0a05"/></g>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" '
        'width="64" height="64">' + "".join(parts) + "</svg>\n"
    )


LEVELS = {
    "none": 0,
    "weak": 1,
    "ok": 2,
    "good": 3,
    "excellent": 4,
}

files = {}
# nm-applet names
for pct, lvl in [("00", 0), ("0", 0), ("25", 1), ("50", 2), ("75", 3), ("100", 4)]:
    files[f"nm-signal-{pct}.svg"] = wifi(lvl)
    files[f"nm-signal-{pct}-secure.svg"] = wifi(lvl, secure=True)
# generic network-manager / status names
for name, lvl in LEVELS.items():
    files[f"network-wireless-signal-{name}.svg"] = wifi(lvl)
    files[f"network-wireless-signal-{name}-secure.svg"] = wifi(lvl, secure=True)
# misc states
files["nm-no-connection.svg"] = wifi(0)
files["network-wireless-offline.svg"] = wifi(0)
files["network-wireless-acquiring.svg"] = wifi(2)
files["network-wireless-encrypted.svg"] = wifi(4, secure=True)
files["network-wireless-connected.svg"] = wifi(4)
files["network-wireless.svg"] = wifi(4)

for name, svg in files.items():
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(svg)
print(f"wrote {len(files)} icons to {OUT}")
```

#### gen_volume_icons.py

```python
#!/usr/bin/env python3
"""Generate Cyberpunk-style audio volume SVG icons (matching wifi style)."""
import os

OUT = os.path.expanduser("~/.icons/Cyberpunk/scalable/status")
os.makedirs(OUT, exist_ok=True)

PRIMARY = "#fcee0a"   # Cyberpunk 2077 classic yellow
ACCENT = "#00f0ff"    # Cyberpunk 2077 cyan (tech accent)
GLITCH = "#ff003c"    # Cyberpunk 2077 red (glitch/shadow layer)
DARK = "#3a3608"      # dim / inactive (dark olive)

SPEAKER = "M 10,26 h 10 l 12,-10 v 32 l -12,-10 h -10 z"

WAVES = [
    ("M 38,26 a 8,8 0 0 1 0,12", 4.5),
    ("M 43,21 a 14,14 0 0 1 0,22", 4.5),
    ("M 48,16 a 20,20 0 0 1 0,32", 4.5),
]


def volume(level, muted=False):
    parts = []
    # glitch shadow
    parts.append('<g transform="translate(-2,2)" opacity="0.6">')
    parts.append(f'<path d="{SPEAKER}" fill="{GLITCH}"/>')
    for i in range(level):
        parts.append(
            f'<path d="{WAVES[i][0]}" fill="none" stroke="{GLITCH}" '
            f'stroke-width="{WAVES[i][1]}" stroke-linecap="round"/>'
        )
    parts.append("</g>")
    # main speaker
    parts.append(f'<path d="{SPEAKER}" fill="{PRIMARY}"/>')
    if muted:
        parts.append(
            f'<path d="M 36,22 l 16,20 M 52,22 l -16,20" fill="none" '
            f'stroke="{ACCENT}" stroke-width="5" stroke-linecap="round"/>'
        )
    else:
        for i in range(level):
            parts.append(
                f'<path d="{WAVES[i][0]}" fill="none" stroke="{PRIMARY}" '
                f'stroke-width="{WAVES[i][1]}" stroke-linecap="round"/>'
            )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" '
        'width="64" height="64">' + "".join(parts) + "</svg>\n"
    )


files = {
    "audio-volume-muted.svg": volume(0, muted=True),
    "audio-volume-low.svg": volume(1),
    "audio-volume-medium.svg": volume(2),
    "audio-volume-high.svg": volume(3),
}
for name, svg in files.items():
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(svg)
print(f"wrote {len(files)} volume icons to {OUT}")
```

### 11.6 Aplicar e verificar

```bash
# 1) Regera os ícones (após editar a paleta, se for o caso)
python3 ~/.icons/Cyberpunk/scripts/gen_wifi_icons.py
python3 ~/.icons/Cyberpunk/scripts/gen_volume_icons.py

# 2) Reinicia os applets e o painel para recarregar os ícones
pkill -x nm-applet; pkill -x volumeicon
nohup nm-applet --sm-disable >/dev/null 2>&1 &
nohup volumeicon >/dev/null 2>&1 &
xfce4-panel -r
```

Verificação de qual arquivo o GTK resolve para cada nome de ícone:

```bash
python3 - <<'EOF'
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk
t = Gtk.IconTheme.get_default()
for n in ['nm-signal-100', 'audio-volume-high']:
    print(n, '->', t.lookup_icon(n, 22, 0).get_filename())
EOF
```

Saída esperada:

```text
nm-signal-100 -> /home/ronin/.icons/Cyberpunk/scalable/status/nm-signal-100.svg
audio-volume-high -> /home/ronin/.icons/Cyberpunk/scalable/status/audio-volume-high.svg
```

### 11.7 Observações

- O `nm-applet` procura os nomes `nm-signal-0/25/50/75/100` (e variantes
  `-secure`); o `volumeicon` usa os nomes `audio-volume-*` do tema GTK.
- Os PNGs originais de volume em `scalable/actions/` foram mantidos, mas
  não são mais usados (os SVGs de `scalable/status/` ganham a busca).
- Se a opção `symbolic-icons` do systray do painel for ativada, será
  necessário gerar também variantes `-symbolic` (monocromáticas).
- Após trocar a paleta, repita a seção 11.6 para aplicar.

---

## 12. Widget OpenCode na área de trabalho

Widget GTK3 fixado na área de trabalho (canto inferior direito, acima do
painel XFCE), no estilo Cyberpunk 2077, exibindo informações do OpenCode:

- versão instalada (`opencode --version`);
- status do serviço local (`opencode service status` + teste de socket);
- número de sessões e mensagens, tokens e custo acumulado;
- título e modelo da última sessão.

Os dados vêm do banco local `~/.local/share/opencode/opencode.db`
(aberto em modo somente leitura) e dos comandos da CLI do OpenCode.

### 12.1 Onde fica

```text
~/.local/bin/opencode-widget     # script executável (Python 3 + GTK3)
```

Requer `python3-gi` (PyGObject) com GTK 3 e as fontes Orbitron,
Rajdhani e Share Tech Mono (já usadas pelos demais widgets Cyberpunk).

### 12.2 Autostart

O widget é iniciado junto com a sessão gráfica. Linha adicionada em
`~/.fluxbox/startup` (logo após o `cyber-power-widget`):

```bash
( sleep 4; "${HOME}/.local/bin/opencode-widget" >/dev/null 2>&1 ) &
```

### 12.3 Script completo

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cyberpunk 2077 desktop widget para OpenCode (Fluxbox/X11).

Mostra versão, status do serviço, sessões, mensagens, tokens,
custo e a última sessão aberta no OpenCode.

Arquivo: ~/.local/bin/opencode-widget
Autostart: ~/.fluxbox/startup
"""

import fcntl
import json
import os
import re
import socket
import sqlite3
import subprocess
import threading
import time
import urllib.parse

import gi

gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, GLib, Gtk  # noqa: E402

# ---------------------------------------------------------------- configuração
APP_ID = "opencode-widget"
LOCK_FILE = f"/tmp/{APP_ID}-{os.getuid()}.lock"
DB_PATH = os.path.expanduser("~/.local/share/opencode/opencode.db")
OPENCODE_BIN = os.path.expanduser("~/.opencode/bin/opencode")
if not os.path.exists(OPENCODE_BIN):
    OPENCODE_BIN = "opencode"

MARGIN_X = 24
MARGIN_BOTTOM = 90  # acima do painel XFCE

DATA_INTERVAL = 5    # segundos (banco local)
NET_INTERVAL = 60    # segundos (versão/serviço)

# Paleta Cyberpunk 2077
YELLOW = "#fcee0a"
CYAN = "#00f0ff"
RED = "#ff003c"
GREEN = "#00ff9f"
DIM = "#5a6270"
TEXT = "#c8d0dc"

CSS = """
window { background-color: transparent; }

.panel {
    background-color: rgba(5, 7, 10, 0.94);
    border: 2px solid #fcee0a;
    border-left: 5px solid #ff003c;
}

.header {
    background-color: #fcee0a;
    padding: 5px 10px 5px 8px;
}
.header .title {
    color: #05070a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 13px;
}
.header .badge {
    background-color: #05070a;
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 10px;
    padding: 1px 7px;
}

.subheader {
    background-color: #0d1117;
    border-bottom: 1px solid #1f2530;
    padding: 3px 10px;
}
.subheader .tag {
    color: #00f0ff;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.subheader .clock {
    color: #fcee0a;
    font-family: "Share Tech Mono";
    font-size: 10px;
}

.body { padding: 8px 10px 6px 10px; }

.logo-main {
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 21px;
}
.logo-glitch {
    color: #ff003c;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 21px;
}
.logo-sub {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 8px;
}

.metric-label {
    color: #00f0ff;
    font-family: "Rajdhani";
    font-weight: bold;
    font-size: 12px;
    min-width: 70px;
}
.metric-value {
    color: #fcee0a;
    font-family: "Share Tech Mono";
    font-size: 10px;
}

.divider { margin: 4px 10px 2px 10px; }
.line-accent { background-color: #fcee0a; min-height: 2px; }
.line-dim { background-color: #232a35; min-height: 2px; }

.section-title {
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: bold;
    font-size: 9px;
}
.section-loc {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.session-title {
    color: #c8d0dc;
    font-family: "Rajdhani";
    font-weight: 600;
    font-size: 12px;
}
.session-meta {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 8px;
}

.footer {
    background-color: #0d1117;
    border-top: 1px solid #1f2530;
    padding: 4px 10px 5px 10px;
}
.footer .left {
    color: #00ff9f;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.footer .right {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
"""


# ------------------------------------------------------------------- utilidades
def markup(text, color=None):
    text = GLib.markup_escape_text(text)
    if color:
        return f'<span foreground="{color}">{text}</span>'
    return text


def human(n):
    n = float(n)
    for unit in ("", "K", "M", "G", "T"):
        if abs(n) < 1000:
            return f"{n:.1f}{unit}" if unit else f"{n:.0f}"
        n /= 1000.0
    return f"{n:.1f}P"


def model_name(raw):
    try:
        data = json.loads(raw or "{}")
        return data.get("id") or "?"
    except (ValueError, TypeError):
        return "?"


def read_stats():
    """Lê o banco local do OpenCode (somente leitura)."""
    stats = {"sessions": 0, "messages": 0, "tokens": 0, "cost": 0.0,
             "last_title": "--", "last_model": "--", "ok": False}
    if not os.path.exists(DB_PATH):
        return stats
    try:
        con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True, timeout=1)
        try:
            stats["sessions"] = con.execute(
                "select count(*) from session_v2").fetchone()[0]
            stats["messages"] = con.execute(
                "select count(*) from session_message").fetchone()[0]
            tok, cost = con.execute(
                "select coalesce(sum(tokens_input+tokens_output),0), "
                "coalesce(sum(cost),0) from session_v2").fetchone()
            stats["tokens"], stats["cost"] = tok, cost
            row = con.execute(
                "select title, model from session_v2 "
                "order by time_updated desc limit 1").fetchone()
            if row:
                stats["last_title"] = (row[0] or "--")[:44]
                stats["last_model"] = model_name(row[1])
        finally:
            con.close()
        stats["ok"] = True
    except sqlite3.Error:
        pass
    return stats


def query_service():
    """Retorna (online, url) consultando 'opencode service status'."""
    try:
        out = subprocess.run(
            [OPENCODE_BIN, "service", "status"],
            capture_output=True, text=True, timeout=8,
        ).stdout.strip()
        m = re.search(r"https?://[^\s]+", out)
        if not m:
            return False, "--"
        url = m.group(0)
        parsed = urllib.parse.urlparse(url)
        host = parsed.hostname or "127.0.0.1"
        port = parsed.port or 80
        with socket.create_connection((host, port), timeout=2):
            return True, url
    except (OSError, subprocess.SubprocessError):
        pass
    return False, "--"


def query_version():
    try:
        out = subprocess.run(
            [OPENCODE_BIN, "--version"],
            capture_output=True, text=True, timeout=8,
        ).stdout.strip()
        return out.replace("opencode", "").strip() or "--"
    except (OSError, subprocess.SubprocessError):
        return "--"


# --------------------------------------------------------------------- widget
class OpenCodeWidget:
    def __init__(self):
        self.version = "--"
        self.service_online = False
        self.service_url = "--"

        self.win = Gtk.Window(title="OpenCode // Cyberpunk Widget")
        self.win.set_decorated(False)
        self.win.set_resizable(False)
        self.win.set_skip_taskbar_hint(True)
        self.win.set_skip_pager_hint(True)
        self.win.set_keep_below(True)
        self.win.set_accept_focus(False)
        self.win.stick()
        try:
            self.win.set_type_hint(Gdk.WindowTypeHint.DESKTOP)
        except Exception:
            pass

        screen = self.win.get_screen()
        visual = screen.get_rgba_visual()
        if visual and screen.is_composited():
            self.win.set_visual(visual)
            self.win.set_app_paintable(True)

        self._load_css()
        self._build()
        self.win.connect("destroy", Gtk.main_quit)
        self.win.add_events(Gdk.EventMask.BUTTON_PRESS_MASK)
        self.win.connect("button-press-event", self._on_click)
        self._build_menu()

    # ---------------------------------------------------------------- aparência
    def _load_css(self):
        provider = Gtk.CssProvider()
        provider.load_from_data(CSS.encode("utf-8"))
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(),
            provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
        )

    def _label(self, text="", cls=None, markup_text=None):
        lbl = Gtk.Label()
        if markup_text is not None:
            lbl.set_markup(markup_text)
        else:
            lbl.set_text(text)
        lbl.set_xalign(0)
        if cls:
            lbl.get_style_context().add_class(cls)
        return lbl

    def _build(self):
        panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        panel.get_style_context().add_class("panel")

        # Cabeçalho amarelo
        header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        header.get_style_context().add_class("header")
        title = self._label("▚ OPENCODE", "title")
        title.set_hexpand(True)
        self.lbl_version = self._label("v--", "badge")
        header.pack_start(title, True, True, 0)
        header.pack_end(self.lbl_version, False, False, 0)
        panel.pack_start(header, False, False, 0)

        # Subcabeçalho com relógio
        sub = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        sub.get_style_context().add_class("subheader")
        tag = self._label("NETRUNNER // CYBERDECK", "tag")
        tag.set_hexpand(True)
        self.lbl_clock = self._label("--:--:--", "clock")
        sub.pack_start(tag, True, True, 0)
        sub.pack_end(self.lbl_clock, False, False, 0)
        panel.pack_start(sub, False, False, 0)

        # Corpo
        body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        body.get_style_context().add_class("body")

        # Logo com glitch (sombra vermelha deslocada)
        logo_wrap = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        overlay = Gtk.Overlay()
        shadow = self._label("OPENCODE", "logo-glitch")
        shadow.set_margin_start(2)
        shadow.set_margin_top(2)
        front = self._label("OPENCODE", "logo-main")
        overlay.add(shadow)
        overlay.add_overlay(front)
        logo_wrap.pack_start(overlay, False, False, 0)
        logo_wrap.pack_start(
            self._label("NIGHT CITY // DESKTOP FEED", "logo-sub"), False, False, 0
        )
        body.pack_start(logo_wrap, False, False, 0)

        # Métricas
        grid = Gtk.Grid(column_spacing=10, row_spacing=3)
        self.lbl_service = self._label(cls="metric-value")
        self.lbl_sessions = self._label(cls="metric-value")
        self.lbl_messages = self._label(cls="metric-value")
        self.lbl_tokens = self._label(cls="metric-value")
        self.lbl_cost = self._label(cls="metric-value")
        rows = [
            ("SERVIÇO", self.lbl_service),
            ("SESSÕES", self.lbl_sessions),
            ("MENSAGENS", self.lbl_messages),
            ("TOKENS", self.lbl_tokens),
            ("CUSTO", self.lbl_cost),
        ]
        for i, (name, value) in enumerate(rows):
            grid.attach(self._label(name, "metric-label"), 0, i, 1, 1)
            grid.attach(value, 1, i, 1, 1)
        body.pack_start(grid, False, False, 0)

        # Divisor
        divider = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=2)
        divider.get_style_context().add_class("divider")
        accent = Gtk.Box()
        accent.get_style_context().add_class("line-accent")
        accent.set_size_request(42, 2)
        rest = Gtk.Box()
        rest.get_style_context().add_class("line-dim")
        rest.set_hexpand(True)
        divider.pack_start(accent, False, False, 0)
        divider.pack_start(rest, True, True, 0)
        body.pack_start(divider, False, False, 0)

        # Última sessão
        shead = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        stitle = self._label("ÚLTIMA SESSÃO", "section-title")
        stitle.set_hexpand(True)
        self.lbl_smodel = self._label("--", "section-loc")
        shead.pack_start(stitle, True, True, 0)
        shead.pack_end(self.lbl_smodel, False, False, 0)
        body.pack_start(shead, False, False, 0)

        self.lbl_last = self._label("--", "session-title")
        self.lbl_last.set_line_wrap(False)
        self.lbl_last.set_ellipsize(3)  # PANGO_ELLIPSIZE_END
        self.lbl_smeta = self._label("AGUARDANDO LINK...", "session-meta")
        body.pack_start(self.lbl_last, False, False, 0)
        body.pack_start(self.lbl_smeta, False, False, 0)

        panel.pack_start(body, False, False, 0)

        # Rodapé
        footer = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        footer.get_style_context().add_class("footer")
        self.lbl_footer = self._label("● NETRUNNER ONLINE", "left")
        self.lbl_footer.set_hexpand(True)
        right = self._label("2077 // X11", "right")
        footer.pack_start(self.lbl_footer, True, True, 0)
        footer.pack_end(right, False, False, 0)
        panel.pack_start(footer, False, False, 0)

        self.win.add(panel)

    # -------------------------------------------------------------------- menu
    def _build_menu(self):
        self.menu = Gtk.Menu()
        item_refresh = Gtk.MenuItem(label="Atualizar dados")
        item_refresh.connect("activate", lambda *_: self._refresh_net_async())
        item_quit = Gtk.MenuItem(label="Sair")
        item_quit.connect("activate", lambda *_: Gtk.main_quit())
        self.menu.append(item_refresh)
        self.menu.append(Gtk.SeparatorMenuItem())
        self.menu.append(item_quit)
        self.menu.show_all()

    def _on_click(self, _widget, event):
        if event.button == 3:
            self.menu.popup_at_pointer(event)
        return False

    # ------------------------------------------------------------------- dados
    def _tick_clock(self):
        self.lbl_clock.set_text(time.strftime("%H:%M:%S"))
        return True

    def _tick_data(self):
        s = read_stats()
        if s["ok"]:
            self.lbl_sessions.set_markup(markup(str(s["sessions"]), YELLOW))
            self.lbl_messages.set_markup(markup(str(s["messages"]), YELLOW))
            self.lbl_tokens.set_markup(markup(human(s["tokens"]), YELLOW))
            self.lbl_cost.set_markup(
                markup(f"US$ {s['cost']:.2f}", RED if s["cost"] else DIM)
            )
            self.lbl_last.set_markup(markup(s["last_title"], TEXT))
            self.lbl_smodel.set_markup(markup(s["last_model"], CYAN))
        else:
            self.lbl_last.set_markup(markup("SEM LINK // [BANCO INDISPONÍVEL]", RED))
        self._apply_service()
        return True

    def _apply_service(self):
        if self.service_online:
            self.lbl_service.set_markup(markup("● ONLINE", GREEN))
            self.lbl_footer.set_markup(markup("● NETRUNNER ONLINE", GREEN))
            self.lbl_smeta.set_markup(markup(self.service_url, DIM))
        else:
            self.lbl_service.set_markup(markup("○ OFFLINE", RED))
            self.lbl_footer.set_markup(markup("○ NETRUNNER OFFLINE", RED))
            self.lbl_smeta.set_markup(markup("SERVIÇO INDISPONÍVEL", DIM))

    def _refresh_net_async(self):
        threading.Thread(target=self._refresh_net, daemon=True).start()

    def _refresh_net(self):
        version = query_version()
        online, url = query_service()
        GLib.idle_add(self._apply_net, version, online, url)

    def _apply_net(self, version, online, url):
        self.version = version
        self.service_online = online
        self.service_url = url
        self.lbl_version.set_text(f"v{version}" if version != "--" else "v--")
        self._apply_service()
        return False

    # -------------------------------------------------------------- posição
    def _place(self):
        screen = self.win.get_screen()
        geo = screen.get_monitor_geometry(screen.get_primary_monitor())
        _w, h = self.win.get_size()
        self.win.move(
            geo.x + MARGIN_X, geo.y + geo.height - h - MARGIN_BOTTOM
        )
        return False

    def run(self):
        self.win.show_all()
        GLib.idle_add(self._place)
        self._tick_clock()
        self._tick_data()
        GLib.timeout_add_seconds(1, self._tick_clock)
        GLib.timeout_add_seconds(DATA_INTERVAL, self._tick_data)
        GLib.timeout_add_seconds(NET_INTERVAL, self._refresh_net_async)
        self._refresh_net_async()
        Gtk.main()


def main():
    lock = open(LOCK_FILE, "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return 0  # já existe uma instância rodando
    app = OpenCodeWidget()
    app.run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### 12.4 Usar e personalizar

```bash
# iniciar manualmente
nohup ~/.local/bin/opencode-widget >/dev/null 2>&1 &

# encerrar
pkill -f opencode-widget
```

Pontos de personalização no topo do script:

| Constante | Padrão | Função |
|---|---|---|
| `MARGIN_X` | `24` | distância da borda esquerda |
| `MARGIN_BOTTOM` | `90` | distância da borda inferior (compensa o painel) |
| `DATA_INTERVAL` | `5` | segundos entre leituras do banco |
| `NET_INTERVAL` | `60` | segundos entre checagens de versão/serviço |
| `YELLOW`/`CYAN`/`RED` | paleta 2077 | cores do widget |

Clique com o botão direito no widget abre o menu (Atualizar dados / Sair).

---

## 13. Sons de eventos (janelas, terminais e erros)

Sons curtos sintetizados em Python e tocados pelo ALSA (`aplay`) quando uma
janela normal é aberta, quando o terminal ou o gerenciador de arquivos abre e
quando um comando do shell termina com erro. O volume é embutido em cada WAV
(pico de amplitude), já que o `aplay` não tem controle de volume por execução.

| Arquivo | Evento | Pico |
|---|---|---|
| `window-open.wav` | abrir janela comum (`NORMAL`/`DIALOG`) | 0.35 |
| `files-open.wav` | abrir pcmanfm/nautilus/dolphin/thunar/nemo | 0.35 |
| `terminal-open.wav` | abrir kitty/xterm/alacritty/wezterm | 0.33 |
| `shutdown.wav` | desligar ou reiniciar (widget de energia) | 0.50 |
| `error.wav` | erro genérico | 0.60 |
| `error-notfound.wav` | comando não encontrado (127) | 0.55 |
| `error-perm.wav` | permissão negada (126) | 0.55 |
| `error-interrupt.wav` | Ctrl-C (130) | 0.45 |

### 13.1 make_event_sounds.py (gerador dos sons)

**Arquivo:** `~/.local/share/sounds/cyberpunk/make_event_sounds.py`

````python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cyberpunk 2077 desktop widget para OpenCode (Fluxbox/X11).

Mostra versão, status do serviço, sessões, mensagens, tokens,
custo e a última sessão aberta no OpenCode.

Arquivo: ~/.local/bin/opencode-widget
Autostart: ~/.fluxbox/startup
"""

import fcntl
import json
import os
import re
import socket
import sqlite3
import subprocess
import threading
import time
import urllib.parse

import gi

gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, GLib, Gtk  # noqa: E402

# ---------------------------------------------------------------- configuração
APP_ID = "opencode-widget"
LOCK_FILE = f"/tmp/{APP_ID}-{os.getuid()}.lock"
DB_PATH = os.path.expanduser("~/.local/share/opencode/opencode.db")
OPENCODE_BIN = os.path.expanduser("~/.opencode/bin/opencode")
if not os.path.exists(OPENCODE_BIN):
    OPENCODE_BIN = "opencode"

MARGIN_X = 24  # distância da borda direita
MARGIN_BOTTOM = 90  # acima do painel XFCE

DATA_INTERVAL = 5    # segundos (banco local)
NET_INTERVAL = 60    # segundos (versão/serviço)

# Paleta Cyberpunk 2077
YELLOW = "#fcee0a"
CYAN = "#00f0ff"
RED = "#ff003c"
GREEN = "#00ff9f"
DIM = "#5a6270"
TEXT = "#c8d0dc"

CSS = """
window { background-color: transparent; }

.panel {
    background-color: rgba(5, 7, 10, 0.94);
    border: 2px solid #fcee0a;
    border-left: 5px solid #ff003c;
}

.header {
    background-color: #fcee0a;
    padding: 5px 10px 5px 8px;
}
.header .title {
    color: #05070a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 13px;
}
.header .badge {
    background-color: #05070a;
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 10px;
    padding: 1px 7px;
}

.subheader {
    background-color: #0d1117;
    border-bottom: 1px solid #1f2530;
    padding: 3px 10px;
}
.subheader .tag {
    color: #00f0ff;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.subheader .clock {
    color: #fcee0a;
    font-family: "Share Tech Mono";
    font-size: 10px;
}

.body { padding: 8px 10px 6px 10px; }

.logo-main {
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 21px;
}
.logo-glitch {
    color: #ff003c;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 21px;
}
.logo-sub {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 8px;
}

.metric-label {
    color: #00f0ff;
    font-family: "Rajdhani";
    font-weight: bold;
    font-size: 12px;
    min-width: 70px;
}
.metric-value {
    color: #fcee0a;
    font-family: "Share Tech Mono";
    font-size: 10px;
}

.divider { margin: 4px 10px 2px 10px; }
.line-accent { background-color: #fcee0a; min-height: 2px; }
.line-dim { background-color: #232a35; min-height: 2px; }

.section-title {
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: bold;
    font-size: 9px;
}
.section-loc {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.session-title {
    color: #c8d0dc;
    font-family: "Rajdhani";
    font-weight: 600;
    font-size: 12px;
}
.session-meta {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 8px;
}

.launch-btn {
    background-color: #0d1117;
    color: #fcee0a;
    border: 1px solid #fcee0a;
    border-radius: 0;
    font-family: "Orbitron";
    font-weight: bold;
    font-size: 9px;
    padding: 5px 8px;
    margin-top: 4px;
}
.launch-btn:hover {
    background-color: #fcee0a;
    color: #05070a;
}
.launch-btn:active {
    background-color: #ff003c;
    color: #05070a;
    border-color: #ff003c;
}

.footer {
    background-color: #0d1117;
    border-top: 1px solid #1f2530;
    padding: 4px 10px 5px 10px;
}
.footer .left {
    color: #00ff9f;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.footer .right {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
"""


# ------------------------------------------------------------------- utilidades
def markup(text, color=None):
    text = GLib.markup_escape_text(text)
    if color:
        return f'<span foreground="{color}">{text}</span>'
    return text


def human(n):
    n = float(n)
    for unit in ("", "K", "M", "G", "T"):
        if abs(n) < 1000:
            return f"{n:.1f}{unit}" if unit else f"{n:.0f}"
        n /= 1000.0
    return f"{n:.1f}P"


def model_name(raw):
    try:
        data = json.loads(raw or "{}")
        return data.get("id") or "?"
    except (ValueError, TypeError):
        return "?"


def read_stats():
    """Lê o banco local do OpenCode (somente leitura)."""
    stats = {"sessions": 0, "messages": 0, "tokens": 0, "cost": 0.0,
             "last_title": "--", "last_model": "--", "ok": False}
    if not os.path.exists(DB_PATH):
        return stats
    try:
        con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True, timeout=1)
        try:
            stats["sessions"] = con.execute(
                "select count(*) from session_v2").fetchone()[0]
            stats["messages"] = con.execute(
                "select count(*) from session_message").fetchone()[0]
            tok, cost = con.execute(
                "select coalesce(sum(tokens_input+tokens_output),0), "
                "coalesce(sum(cost),0) from session_v2").fetchone()
            stats["tokens"], stats["cost"] = tok, cost
            row = con.execute(
                "select title, model from session_v2 "
                "order by time_updated desc limit 1").fetchone()
            if row:
                stats["last_title"] = (row[0] or "--")[:44]
                stats["last_model"] = model_name(row[1])
        finally:
            con.close()
        stats["ok"] = True
    except sqlite3.Error:
        pass
    return stats


def query_service():
    """Retorna (online, url) consultando 'opencode service status'."""
    try:
        out = subprocess.run(
            [OPENCODE_BIN, "service", "status"],
            capture_output=True, text=True, timeout=8,
        ).stdout.strip()
        m = re.search(r"https?://[^\s]+", out)
        if not m:
            return False, "--"
        url = m.group(0)
        parsed = urllib.parse.urlparse(url)
        host = parsed.hostname or "127.0.0.1"
        port = parsed.port or 80
        with socket.create_connection((host, port), timeout=2):
            return True, url
    except (OSError, subprocess.SubprocessError):
        pass
    return False, "--"


def query_version():
    try:
        out = subprocess.run(
            [OPENCODE_BIN, "--version"],
            capture_output=True, text=True, timeout=8,
        ).stdout.strip()
        return out.replace("opencode", "").strip() or "--"
    except (OSError, subprocess.SubprocessError):
        return "--"


# --------------------------------------------------------------------- widget
class OpenCodeWidget:
    def __init__(self):
        self.version = "--"
        self.service_online = False
        self.service_url = "--"

        self.win = Gtk.Window(title="OpenCode // Cyberpunk Widget")
        self.win.set_decorated(False)
        self.win.set_resizable(False)
        self.win.set_skip_taskbar_hint(True)
        self.win.set_skip_pager_hint(True)
        self.win.set_keep_below(True)
        self.win.set_accept_focus(False)
        self.win.stick()
        try:
            self.win.set_type_hint(Gdk.WindowTypeHint.DESKTOP)
        except Exception:
            pass

        screen = self.win.get_screen()
        visual = screen.get_rgba_visual()
        if visual and screen.is_composited():
            self.win.set_visual(visual)
            self.win.set_app_paintable(True)

        self._load_css()
        self._build()
        self.win.connect("destroy", Gtk.main_quit)
        self.win.add_events(Gdk.EventMask.BUTTON_PRESS_MASK)
        self.win.connect("button-press-event", self._on_click)
        self._build_menu()

    # ---------------------------------------------------------------- aparência
    def _load_css(self):
        provider = Gtk.CssProvider()
        provider.load_from_data(CSS.encode("utf-8"))
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(),
            provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
        )

    def _label(self, text="", cls=None, markup_text=None):
        lbl = Gtk.Label()
        if markup_text is not None:
            lbl.set_markup(markup_text)
        else:
            lbl.set_text(text)
        lbl.set_xalign(0)
        if cls:
            lbl.get_style_context().add_class(cls)
        return lbl

    def _build(self):
        panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        panel.get_style_context().add_class("panel")

        # Cabeçalho amarelo
        header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        header.get_style_context().add_class("header")
        title = self._label("▚ OPENCODE", "title")
        title.set_hexpand(True)
        self.lbl_version = self._label("v--", "badge")
        header.pack_start(title, True, True, 0)
        header.pack_end(self.lbl_version, False, False, 0)
        panel.pack_start(header, False, False, 0)

        # Subcabeçalho com relógio
        sub = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        sub.get_style_context().add_class("subheader")
        tag = self._label("NETRUNNER // CYBERDECK", "tag")
        tag.set_hexpand(True)
        self.lbl_clock = self._label("--:--:--", "clock")
        sub.pack_start(tag, True, True, 0)
        sub.pack_end(self.lbl_clock, False, False, 0)
        panel.pack_start(sub, False, False, 0)

        # Corpo
        body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        body.get_style_context().add_class("body")

        # Logo com glitch (sombra vermelha deslocada)
        logo_wrap = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        overlay = Gtk.Overlay()
        shadow = self._label("OPENCODE", "logo-glitch")
        shadow.set_margin_start(2)
        shadow.set_margin_top(2)
        front = self._label("OPENCODE", "logo-main")
        overlay.add(shadow)
        overlay.add_overlay(front)
        logo_wrap.pack_start(overlay, False, False, 0)
        logo_wrap.pack_start(
            self._label("NIGHT CITY // DESKTOP FEED", "logo-sub"), False, False, 0
        )
        body.pack_start(logo_wrap, False, False, 0)

        # Métricas
        grid = Gtk.Grid(column_spacing=10, row_spacing=3)
        self.lbl_service = self._label(cls="metric-value")
        self.lbl_sessions = self._label(cls="metric-value")
        self.lbl_messages = self._label(cls="metric-value")
        self.lbl_tokens = self._label(cls="metric-value")
        self.lbl_cost = self._label(cls="metric-value")
        rows = [
            ("SERVIÇO", self.lbl_service),
            ("SESSÕES", self.lbl_sessions),
            ("MENSAGENS", self.lbl_messages),
            ("TOKENS", self.lbl_tokens),
            ("CUSTO", self.lbl_cost),
        ]
        for i, (name, value) in enumerate(rows):
            grid.attach(self._label(name, "metric-label"), 0, i, 1, 1)
            grid.attach(value, 1, i, 1, 1)
        body.pack_start(grid, False, False, 0)

        # Divisor
        divider = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=2)
        divider.get_style_context().add_class("divider")
        accent = Gtk.Box()
        accent.get_style_context().add_class("line-accent")
        accent.set_size_request(42, 2)
        rest = Gtk.Box()
        rest.get_style_context().add_class("line-dim")
        rest.set_hexpand(True)
        divider.pack_start(accent, False, False, 0)
        divider.pack_start(rest, True, True, 0)
        body.pack_start(divider, False, False, 0)

        # Última sessão
        shead = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        stitle = self._label("ÚLTIMA SESSÃO", "section-title")
        stitle.set_hexpand(True)
        self.lbl_smodel = self._label("--", "section-loc")
        shead.pack_start(stitle, True, True, 0)
        shead.pack_end(self.lbl_smodel, False, False, 0)
        body.pack_start(shead, False, False, 0)

        self.lbl_last = self._label("--", "session-title")
        self.lbl_last.set_line_wrap(False)
        self.lbl_last.set_ellipsize(3)  # PANGO_ELLIPSIZE_END
        self.lbl_smeta = self._label("AGUARDANDO LINK...", "session-meta")
        body.pack_start(self.lbl_last, False, False, 0)
        body.pack_start(self.lbl_smeta, False, False, 0)

        # Botão para abrir o OpenCode no kitty
        self.btn_launch = Gtk.Button(label="▶  ABRIR OPENCODE NO KITTY")
        self.btn_launch.get_style_context().add_class("launch-btn")
        self.btn_launch.set_relief(Gtk.ReliefStyle.NONE)
        self.btn_launch.set_tooltip_text("Inicia o OpenCode em uma janela do kitty")
        self.btn_launch.connect("clicked", self._launch_opencode)
        body.pack_start(self.btn_launch, False, False, 0)

        panel.pack_start(body, False, False, 0)

        # Rodapé
        footer = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        footer.get_style_context().add_class("footer")
        self.lbl_footer = self._label("● NETRUNNER ONLINE", "left")
        self.lbl_footer.set_hexpand(True)
        right = self._label("2077 // X11", "right")
        footer.pack_start(self.lbl_footer, True, True, 0)
        footer.pack_end(right, False, False, 0)
        panel.pack_start(footer, False, False, 0)

        self.win.add(panel)

    # -------------------------------------------------------------------- menu
    def _build_menu(self):
        self.menu = Gtk.Menu()
        item_refresh = Gtk.MenuItem(label="Atualizar dados")
        item_refresh.connect("activate", lambda *_: self._refresh_net_async())
        item_quit = Gtk.MenuItem(label="Sair")
        item_quit.connect("activate", lambda *_: Gtk.main_quit())
        self.menu.append(item_refresh)
        self.menu.append(Gtk.SeparatorMenuItem())
        self.menu.append(item_quit)
        self.menu.show_all()

    def _on_click(self, _widget, event):
        if event.button == 3:
            self.menu.popup_at_pointer(event)
        return False

    # ---------------------------------------------------------------- ações
    def _launch_opencode(self, *_):
        """Abre o OpenCode em uma janela do kitty."""
        try:
            subprocess.Popen(
                ["kitty", "--title", "OPENCODE // NIGHT CITY", OPENCODE_BIN],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
        except OSError:
            pass

    # ------------------------------------------------------------------- dados
    def _tick_clock(self):
        self.lbl_clock.set_text(time.strftime("%H:%M:%S"))
        return True

    def _tick_data(self):
        s = read_stats()
        if s["ok"]:
            self.lbl_sessions.set_markup(markup(str(s["sessions"]), YELLOW))
            self.lbl_messages.set_markup(markup(str(s["messages"]), YELLOW))
            self.lbl_tokens.set_markup(markup(human(s["tokens"]), YELLOW))
            self.lbl_cost.set_markup(
                markup(f"US$ {s['cost']:.2f}", RED if s["cost"] else DIM)
            )
            self.lbl_last.set_markup(markup(s["last_title"], TEXT))
            self.lbl_smodel.set_markup(markup(s["last_model"], CYAN))
        else:
            self.lbl_last.set_markup(markup("SEM LINK // [BANCO INDISPONÍVEL]", RED))
        self._apply_service()
        return True

    def _apply_service(self):
        if self.service_online:
            self.lbl_service.set_markup(markup("● ONLINE", GREEN))
            self.lbl_footer.set_markup(markup("● NETRUNNER ONLINE", GREEN))
            self.lbl_smeta.set_markup(markup(self.service_url, DIM))
        else:
            self.lbl_service.set_markup(markup("○ OFFLINE", RED))
            self.lbl_footer.set_markup(markup("○ NETRUNNER OFFLINE", RED))
            self.lbl_smeta.set_markup(markup("SERVIÇO INDISPONÍVEL", DIM))

    def _refresh_net_async(self):
        threading.Thread(target=self._refresh_net, daemon=True).start()

    def _refresh_net(self):
        version = query_version()
        online, url = query_service()
        GLib.idle_add(self._apply_net, version, online, url)

    def _apply_net(self, version, online, url):
        self.version = version
        self.service_online = online
        self.service_url = url
        self.lbl_version.set_text(f"v{version}" if version != "--" else "v--")
        self._apply_service()
        return False

    # -------------------------------------------------------------- posição
    def _place(self):
        screen = self.win.get_screen()
        geo = screen.get_monitor_geometry(screen.get_primary_monitor())
        _w, h = self.win.get_size()
        self.win.move(
            geo.x + geo.width - _w - MARGIN_X,
            geo.y + geo.height - h - MARGIN_BOTTOM,
        )
        return False

    def run(self):
        self.win.show_all()
        GLib.idle_add(self._place)
        self._tick_clock()
        self._tick_data()
        GLib.timeout_add_seconds(1, self._tick_clock)
        GLib.timeout_add_seconds(DATA_INTERVAL, self._tick_data)
        GLib.timeout_add_seconds(NET_INTERVAL, self._refresh_net_async)
        self._refresh_net_async()
        Gtk.main()


def main():
    lock = open(LOCK_FILE, "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return 0  # já existe uma instância rodando
    app = OpenCodeWidget()
    app.run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
````

### 13.2 cyber-sound (tocador com fila)

**Arquivo:** `~/.local/bin/cyber-sound`

````bash
#!/usr/bin/env bash
# Toca um som do tema Cyberpunk 2077 (ALSA/aplay).
# Uso: cyber-sound [--wait] window-open
# A fila (flock) evita "device busy" quando vários eventos disparam juntos.
# --wait toca em primeiro plano (usado antes de desligar a máquina).
DIR="${HOME}/.local/share/sounds/cyberpunk"
wait_mode=0
[ "${1:-}" = "--wait" ] && { wait_mode=1; shift; }
f="${DIR}/${1:-}.wav"
[ -n "${1:-}" ] && [ -r "$f" ] || exit 0

if [ "$wait_mode" = 1 ]; then
    (
        flock -w 2 9 || exit 0
        aplay -q "$f"
    ) 9>/tmp/cyber-sound.lock >/dev/null 2>&1
else
    (
        flock -w 0.5 9 || exit 0
        aplay -q "$f"
    ) 9>/tmp/cyber-sound.lock >/dev/null 2>&1 &
fi
````

`flock` em `/tmp/cyber-sound.lock` serializa as reproduções para evitar
`device busy` no ALSA quando vários eventos disparam juntos. Com `--wait` o
som toca em primeiro plano; é o modo usado pelo `cyber-power-widget` antes do
`systemctl poweroff`/`reboot`, para o som terminar antes da sessão cair.

### 13.3 cyber-window-sounds (sons ao abrir janelas)

**Arquivo:** `~/.local/bin/cyber-window-sounds`

````bash
#!/usr/bin/env bash
# Toca sons ao abrir janelas conforme o WM_CLASS (Fluxbox/X11).
# Iniciado por ~/.fluxbox/startup. Uso: cyber-window-sounds
set -u
SND="${HOME}/.local/bin/cyber-sound"

prev=$(xprop -root _NET_CLIENT_LIST 2>/dev/null | sed 's/.*# //')

xprop -root -spy _NET_CLIENT_LIST 2>/dev/null | while IFS= read -r line; do
    ids="${line#*# }"
    for id in ${ids//,/ }; do
        case " ${prev} " in *" ${id} "*) continue ;; esac

        # ignora painéis, desktop, menus e widgets (só janelas normais/diálogos)
        wtype=$(xprop -id "$id" _NET_WM_WINDOW_TYPE 2>/dev/null)
        case "$wtype" in
            *_NET_WM_WINDOW_TYPE_NORMAL*|*_NET_WM_WINDOW_TYPE_DIALOG*) ;;
            *) continue ;;
        esac

        cls=$(xprop -id "$id" WM_CLASS 2>/dev/null | sed 's/.*= //' | tr '[:upper:]' '[:lower:]')
        case "$cls" in
            *nautilus*|*pcmanfm*|*dolphin*|*thunar*|*nemo*) "${SND}" files-open ;;
            *kitty*|*xterm*|*alacritty*|*wezterm*)          "${SND}" terminal-open ;;
            *)                                             "${SND}" window-open ;;
        esac
    done
    prev="$ids"
done
````

Observa `_NET_CLIENT_LIST` com `xprop -spy`, ignora painéis/desktop/menus
(só janelas `NORMAL` ou `DIALOG`) e escolhe o som pelo `WM_CLASS`.

### 13.4 Ganchos

`~/.bashrc` (som de erro por código de saída):

````bash
# Cyberpunk 2077: som de erro por tipo de falha (exit code)
_cyber_bell() {
    local st=$?
    case $st in
        0) ;;
        127) "$HOME/.local/bin/cyber-sound" error-notfound ;;
        126) "$HOME/.local/bin/cyber-sound" error-perm ;;
        130) "$HOME/.local/bin/cyber-sound" error-interrupt ;;
        *)   "$HOME/.local/bin/cyber-sound" error ;;
    esac
    return $st
}
PROMPT_COMMAND="_cyber_bell; $PROMPT_COMMAND"
````

`~/.fluxbox/startup` (inicia o watcher de janelas):

````bash
"${HOME}/.local/bin/cyber-window-sounds" &
````

`~/.Xresources` (bell do xterm):

````config
XTerm*bellCommand: /home/ronin/.local/bin/cyber-sound error
````

O kitty mantém `enable_audio_bell no`; os erros nele são cobertos pelo gancho
do `.bashrc`.

## 14. Widget de rádio (cyber-radio-widget)

Widget GTK3 fixado na área de trabalho (canto inferior esquerdo, acima do
painel XFCE), no estilo Cyberpunk 2077: toca uma sequência de trilhas
synthwave próprias com temática de Night City, com player completo e
playlist clicável.

- faixas WAV geradas localmente (sem internet e sem dependências externas);
- play/pause, faixa anterior/próxima, parar e volume (ALSA `amixer`);
- barra de progresso, tempo decorrido/total e equalizador animado;
- playlist com as 10 faixas e destaque da faixa atual;
- clique direito abre menu (reproduzir, avançar, parar, sair);
- arraste o cabeçalho para mover o widget.

### 14.1 Onde fica

```text
~/.local/bin/cyber-radio-widget              # script executável (Python 3 + GTK3)
~/.local/share/sounds/cyberpunk/radio/       # trilhas e gerador
├── make_radio_tracks.py                    # gerador das trilhas (Python puro)
├── track-01-neon-rain.wav
├── track-02-arasaka-chrome.wav
├── track-03-afterlife.wav
├── track-04-blackwall-breach.wav
└── track-05-badlands-drive.wav
```

Requer `python3-gi` (PyGObject) com GTK 3, `aplay` (alsa-utils), `amixer`
(alsa-utils) e as fontes Orbitron, Rajdhani e Share Tech Mono (já usadas
pelos demais widgets Cyberpunk).

### 14.2 Autostart

Linha adicionada em `~/.fluxbox/startup`:

```bash
( sleep 5; "${HOME}/.local/bin/cyber-radio-widget" >/dev/null 2>&1 ) &
```

### 14.3 Gerador das trilhas (make_radio_tracks.py)

As trilhas são sintetizadas em Python puro (sem numpy): osciladores,
envelopes ADSR, filtro passa-baixa de um polo, bateria sintética e
composição em menor natural. Para regerar tudo:

```bash
python3 ~/.local/share/sounds/cyberpunk/radio/make_radio_tracks.py
```

**Arquivo:** `~/.local/share/sounds/cyberpunk/radio/make_radio_tracks.py`

````python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GERADOR DE TRILHAS :: rádio Cyberpunk 2077 (synthwave em Python puro).

Cria as faixas WAV tocadas pelo widget ~/.local/bin/cyber-radio-widget.
Sem dependências externas: só math, random, wave e struct.

Arquivo: ~/.local/share/sounds/cyberpunk/radio/make_radio_tracks.py
Uso:     python3 make_radio_tracks.py
"""

import math
import os
import random
import struct
import wave

SR = 22050          # taxa de amostragem
TAU = 2.0 * math.pi
OUT_DIR = os.path.dirname(os.path.abspath(__file__))


# --------------------------------------------------------------------- síntese
def note_hz(midi):
    """Frequência (Hz) de uma nota MIDI."""
    return 440.0 * 2.0 ** ((midi - 69) / 12.0)


def osc(kind, phase):
    """Oscilador básico; phase em [0, 1)."""
    if kind == "sine":
        return math.sin(TAU * phase)
    if kind == "saw":
        return 2.0 * phase - 1.0
    if kind == "square":
        return 1.0 if phase < 0.5 else -1.0
    if kind == "pulse":
        return 1.0 if phase < 0.25 else -1.0
    if kind == "triangle":
        return 4.0 * abs(phase - 0.5) - 1.0
    return 0.0


def add_note(buf, start, dur, hz, amp=0.2, kind="saw", attack=0.01, decay=0.08,
             sustain=0.6, release=0.12, detune=0.0, cutoff=None):
    """Soma uma nota (com envelope ADSR e filtro passa-baixa opcional) no buffer."""
    n = int((dur + release) * SR)
    start = int(start * SR)
    if start >= len(buf):
        return
    hz2 = hz * 2.0 ** (detune / 1200.0) if detune else 0.0
    ph1 = ph2 = 0.0
    lp = 0.0
    inv = 1.0 / SR
    for i in range(n):
        t = i * inv
        if t < attack:
            env = t / attack
        elif t < attack + decay:
            env = 1.0 - (1.0 - sustain) * (t - attack) / decay
        elif t < dur:
            env = sustain
        else:
            env = sustain * max(0.0, 1.0 - (t - dur) / release)
        if env <= 0.0:
            break
        s = osc(kind, ph1)
        ph1 += hz * inv
        if ph1 >= 1.0:
            ph1 -= 1.0
        if detune:
            s += 0.55 * osc(kind, ph2)
            ph2 += hz2 * inv
            if ph2 >= 1.0:
                ph2 -= 1.0
        if cutoff:
            lp += cutoff * (s - lp)
            s = lp
        idx = start + i
        if idx < len(buf):
            buf[idx] += amp * env * s


def add_kick(buf, start, amp=0.9):
    n = int(0.32 * SR)
    start = int(start * SR)
    ph = 0.0
    for i in range(n):
        idx = start + i
        if idx >= len(buf):
            break
        t = i / SR
        env = math.exp(-t * 16.0)
        freq = 42.0 + 85.0 * math.exp(-t * 28.0)
        ph += TAU * freq / SR
        buf[idx] += amp * env * math.sin(ph)


def add_snare(buf, start, amp=0.5):
    n = int(0.22 * SR)
    start = int(start * SR)
    rnd = random.Random(start + 7)
    ph = 0.0
    prev = 0.0
    for i in range(n):
        idx = start + i
        if idx >= len(buf):
            break
        t = i / SR
        env = math.exp(-t * 22.0)
        nz = rnd.uniform(-1.0, 1.0)
        hp = nz - prev * 0.6
        prev = nz
        ph += TAU * 185.0 / SR
        buf[idx] += amp * env * (0.7 * hp + 0.3 * math.sin(ph))


def add_hat(buf, start, amp=0.16, open_=False):
    n = int((0.18 if open_ else 0.05) * SR)
    start = int(start * SR)
    rnd = random.Random(start + 31)
    prev = 0.0
    for i in range(n):
        idx = start + i
        if idx >= len(buf):
            break
        t = i / SR
        env = math.exp(-t * (18.0 if open_ else 55.0))
        nz = rnd.uniform(-1.0, 1.0)
        hp = nz - prev
        prev = nz
        buf[idx] += amp * env * hp


# ------------------------------------------------------------------ composição
SCALE = [0, 2, 3, 5, 7, 8, 10]  # menor natural


def render_track(bpm, root, progression, bars=16, style=0, seed=1, lead=True):
    """Renderiza uma faixa completa (buffer float em [-1, 1])."""
    beat = 60.0 / bpm
    bar = 4.0 * beat
    total = bars * bar + 2.5
    buf = [0.0] * int(total * SR)
    rnd = random.Random(seed)

    for b in range(bars):
        t0 = b * bar
        deg, quality = progression[b % len(progression)]
        chord_root = root + deg
        third = 3 if quality == "min" else 4
        tones = [chord_root, chord_root + third, chord_root + 7]

        # pad (acorde sustentado, levemente desafinado)
        for j, tone in enumerate(tones + [chord_root + 12]):
            add_note(buf, t0, bar * 0.95, note_hz(tone + 12), 0.055, "saw",
                     attack=0.35, decay=0.25, sustain=0.75, release=0.7,
                     detune=8 if j % 2 else -8, cutoff=0.10)

        # baixo (colcheias)
        for k in range(8):
            tt = t0 + k * beat / 2.0
            n = chord_root - 12
            if k % 4 == 3:
                n += 7
            add_note(buf, tt, beat * 0.42, note_hz(n), 0.22, "square",
                     attack=0.005, decay=0.05, sustain=0.5, release=0.08,
                     cutoff=0.25)

        # arpejo (semicolcheias)
        pat = [0, 1, 2, 1, 0, 2, 1, 2, 0, 1, 2, 1, 2, 0, 1, 2]
        for k in range(16):
            tt = t0 + k * beat / 4.0
            tone = tones[pat[k] % len(tones)] + 12
            if k % 8 == 7:
                tone += 12
            add_note(buf, tt, beat * 0.22, note_hz(tone), 0.10, "saw",
                     attack=0.003, decay=0.04, sustain=0.35, release=0.06,
                     cutoff=0.45)

        # bateria
        for k in range(4):
            if style == 0 and k in (0, 2):
                add_kick(buf, t0 + k * beat, 0.85)
            elif style == 1:
                add_kick(buf, t0 + k * beat, 0.80)
            elif style == 2 and k in (0, 2, 3):
                add_kick(buf, t0 + k * beat, 0.80)
        add_snare(buf, t0 + beat, 0.50)
        add_snare(buf, t0 + 3 * beat, 0.50)
        for k in range(8):
            add_hat(buf, t0 + k * beat / 2.0, 0.16 if k % 2 else 0.10,
                    open_=(k == 7))
        if b % 8 == 7:  # viradinha
            for k in range(4):
                add_snare(buf, t0 + 3 * beat + k * beat / 4.0, 0.22 + 0.09 * k)

        # lead na segunda metade
        if lead and b >= bars // 2 and b % 2 == 0:
            motif = [0, 7, 5, 3]
            for k, sd in enumerate(motif):
                tt = t0 + k * beat
                add_note(buf, tt, beat * 0.8, note_hz(root + 12 + SCALE[sd % 7]),
                         0.11, "triangle", attack=0.02, decay=0.12,
                         sustain=0.55, release=0.25, cutoff=0.5)

        # brilho aleatório estilo neon
        if rnd.random() < 0.35:
            tt = t0 + rnd.choice([0, 1, 2, 3]) * beat + beat / 2.0
            add_note(buf, tt, 0.08, note_hz(root + 24 + rnd.choice(SCALE)),
                     0.05, "sine", attack=0.002, decay=0.05, sustain=0.2,
                     release=0.1)

    return buf


def finalize(buf, fade_in=0.4, fade_out=1.8):
    """Normaliza, aplica fade e converte para PCM 16 bits."""
    peak = max(1e-9, max(abs(v) for v in buf))
    gain = 0.85 / peak
    n = len(buf)
    fi = int(fade_in * SR)
    fo = int(fade_out * SR)
    pcm = bytearray()
    for i, v in enumerate(buf):
        s = v * gain
        if i < fi:
            s *= i / fi
        if i > n - fo:
            s *= max(0.0, (n - i) / fo)
        s = max(-1.0, min(1.0, s))
        pcm += struct.pack("<h", int(s * 32767))
    return bytes(pcm)


def write_wav(path, pcm):
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm)


# --------------------------------------------------------------------- faixas
TRACKS = [
    # (arquivo, bpm, root, progressão, barras, estilo, seed, lead)
    ("track-01-neon-rain.wav", 100, 57,  # A menor
     [(0, "min"), (8, "maj"), (3, "maj"), (10, "maj")], 16, 0, 11, True),
    ("track-02-arasaka-chrome.wav", 118, 52,  # E menor
     [(0, "min"), (10, "maj"), (8, "maj"), (7, "maj")], 16, 1, 22, True),
    ("track-03-afterlife.wav", 90, 50,  # D menor
     [(0, "min"), (5, "min"), (8, "maj"), (7, "maj")], 16, 2, 33, True),
    ("track-04-blackwall-breach.wav", 128, 54,  # F# menor
     [(0, "min"), (1, "maj"), (0, "min"), (8, "maj")], 16, 1, 44, True),
    ("track-05-badlands-drive.wav", 110, 48,  # C menor
     [(0, "min"), (8, "maj"), (10, "maj"), (5, "min")], 16, 0, 55, True),
    ("track-06-jig-jig-street.wav", 112, 55,  # G menor
     [(0, "min"), (5, "min"), (8, "maj"), (7, "maj")], 16, 0, 66, True),
    ("track-07-soulkiller.wav", 96, 53,  # F menor
     [(0, "min"), (3, "maj"), (8, "maj"), (10, "maj")], 16, 2, 77, True),
    ("track-08-ghost-town.wav", 84, 51,  # D# menor
     [(0, "min"), (8, "maj"), (5, "min"), (7, "maj")], 16, 2, 88, True),
    ("track-09-chooh2-overdrive.wav", 124, 50,  # D menor
     [(0, "min"), (10, "maj"), (8, "maj"), (5, "min")], 16, 1, 99, True),
    ("track-10-alt-cunningham.wav", 130, 56,  # G# menor
     [(0, "min"), (1, "maj"), (3, "maj"), (0, "min")], 16, 1, 111, True),
]


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for name, bpm, root, prog, bars, style, seed, lead in TRACKS:
        print(f"[radio] gerando {name} ({bpm} BPM)...", flush=True)
        buf = render_track(bpm, root, prog, bars=bars, style=style,
                           seed=seed, lead=lead)
        pcm = finalize(buf)
        path = os.path.join(OUT_DIR, name)
        write_wav(path, pcm)
        secs = len(pcm) / 2 / SR
        print(f"[radio]   ok: {path} ({secs:.1f}s, {len(pcm) / 1048576:.1f} MB)")
    print("[radio] trilhas prontas.")


if __name__ == "__main__":
    main()
````

### 14.4 Script completo (cyber-radio-widget)

**Arquivo:** `~/.local/bin/cyber-radio-widget`

````python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cyberpunk 2077 :: widget de rádio para Fluxbox/X11.
Player de trilhas synthwave (WAV) com tema Night City: amarelo #fcee0a,
ciano #00f0ff, magenta #ff2a6d e vermelho #ff003c.

Arquivo: ~/.local/bin/cyber-radio-widget
Autostart: ~/.fluxbox/startup
Trilhas: ~/.local/share/sounds/cyberpunk/radio/
"""

import fcntl
import math
import os
import re
import subprocess
import sys
import threading
import time
import wave

import gi

gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, GLib, Gtk  # noqa: E402

# ---------------------------------------------------------------- configuração
APP_ID = "cyber-radio-widget"
LOCK_FILE = f"/tmp/{APP_ID}-{os.getuid()}.lock"

RADIO_DIR = os.path.expanduser("~/.local/share/sounds/cyberpunk/radio")

MARGIN_X = 24        # distância da borda esquerda
MARGIN_BOTTOM = 90   # acima do painel XFCE

TRACKS = [
    ("NEON RAIN", "WATSON // SYNTHWAVE", "track-01-neon-rain.wav"),
    ("ARASAKA CHROME", "CITY CENTER // INDUSTRIAL", "track-02-arasaka-chrome.wav"),
    ("AFTERLIFE", "THE GLEN // DARK SYNTH", "track-03-afterlife.wav"),
    ("BLACKWALL BREACH", "NET // CYBERPUNK", "track-04-blackwall-breach.wav"),
    ("BADLANDS DRIVE", "NOMAD // OUTRUN", "track-05-badlands-drive.wav"),
    ("JIG JIG STREET", "KABUKI // GROOVE", "track-06-jig-jig-street.wav"),
    ("SOULKILLER", "ARASAKA // DARKWAVE", "track-07-soulkiller.wav"),
    ("GHOST TOWN", "PACIFICA // CHILLSYNTH", "track-08-ghost-town.wav"),
    ("CHOOH2 OVERDRIVE", "HIGHWAY // OUTRUN", "track-09-chooh2-overdrive.wav"),
    ("ALT CUNNINGHAM", "BLACKWALL // GLITCH", "track-10-alt-cunningham.wav"),
]

# Paleta Cyberpunk 2077
YELLOW = "#fcee0a"
CYAN = "#00f0ff"
RED = "#ff003c"
MAGENTA = "#ff2a6d"
GREEN = "#00ff9f"
DIM = "#5a6270"
TEXT = "#c8d0dc"

CSS = """
window { background-color: transparent; }

.panel {
    background-color: rgba(5, 7, 10, 0.94);
    border: 2px solid #fcee0a;
    border-left: 5px solid #ff003c;
}

.header {
    background-color: #fcee0a;
    padding: 5px 10px 5px 8px;
}
.header .title {
    color: #05070a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 13px;
}
.header .badge {
    background-color: #05070a;
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 10px;
    padding: 1px 7px;
}

.subheader {
    background-color: #0d1117;
    border-bottom: 1px solid #1f2530;
    padding: 3px 10px;
}
.subheader .tag {
    color: #00f0ff;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.subheader .clock {
    color: #fcee0a;
    font-family: "Share Tech Mono";
    font-size: 10px;
}

.body { padding: 8px 10px 6px 10px; }

.section-title {
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: bold;
    font-size: 9px;
}
.section-num {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 9px;
}

.track-title {
    color: #fcee0a;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 17px;
}
.track-sub {
    color: #00f0ff;
    font-family: "Share Tech Mono";
    font-size: 9px;
}

.eq {
    color: #00f0ff;
    font-family: "Share Tech Mono";
    font-size: 12px;
}
.eq.off { color: #2a3140; }

.time {
    color: #8a93a3;
    font-family: "Share Tech Mono";
    font-size: 9px;
}

progressbar trough {
    min-height: 6px;
    border-radius: 0;
    background-color: #10151c;
    border: 1px solid #232a35;
}
progressbar progress {
    border-radius: 0;
    background-color: #00f0ff;
}
progressbar.paused progress { background-color: #fcee0a; }

button.ctrl {
    background-color: transparent;
    background-image: none;
    border: 1px solid #2a3140;
    border-radius: 0;
    box-shadow: none;
    color: #00f0ff;
    font-family: "Orbitron";
    font-weight: 900;
    font-size: 12px;
    padding: 3px 9px;
}
button.ctrl:hover {
    border-color: #fcee0a;
    color: #fcee0a;
    background-color: rgba(252, 238, 10, 0.08);
}
button.ctrl.play {
    background-color: #fcee0a;
    border-color: #fcee0a;
    color: #05070a;
}
button.ctrl.play:hover { background-color: #fff36b; }

.vol-label {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 8px;
}

scale trough {
    min-height: 4px;
    background-color: #10151c;
    border: 1px solid #232a35;
}
scale highlight { background-color: #fcee0a; }
scale slider {
    min-width: 7px;
    min-height: 13px;
    background-color: #00f0ff;
    border: none;
    border-radius: 0;
}

.divider { margin: 6px 0 3px 0; }
.line-accent { background-color: #fcee0a; min-height: 2px; }
.line-dim { background-color: #232a35; min-height: 2px; }

list, list row { background-color: transparent; }
list row {
    padding: 2px 4px;
    border-left: 2px solid transparent;
}
list row:hover { background-color: rgba(0, 240, 255, 0.07); }
list row.active {
    background-color: rgba(252, 238, 10, 0.10);
    border-left: 3px solid #fcee0a;
}
.pl-num {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 8px;
}
.pl-title {
    color: #c8d0dc;
    font-family: "Rajdhani";
    font-weight: 600;
    font-size: 11px;
}
list row.active .pl-title { color: #fcee0a; }
.pl-dur {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 8px;
}

.footer {
    background-color: #0d1117;
    border-top: 1px solid #1f2530;
    padding: 4px 10px 5px 10px;
}
.footer .left {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 9px;
}
.footer .left.on { color: #00ff9f; }
.footer .right {
    color: #5a6270;
    font-family: "Share Tech Mono";
    font-size: 9px;
}

menu {
    background-color: #0d1117;
    border: 1px solid #00f0ff;
}
menu menuitem {
    color: #c8d0dc;
    font-family: "Rajdhani";
    font-size: 11px;
}
menu menuitem:hover { background-color: #fcee0a; color: #05070a; }
"""


# ------------------------------------------------------------------- utilidades
def mmss(seconds):
    seconds = int(max(0, seconds))
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


def wav_duration(path):
    try:
        with wave.open(path, "rb") as wf:
            return wf.getnframes() / float(wf.getframerate() or 1)
    except (OSError, wave.Error, ZeroDivisionError):
        return 0.0


def master_volume():
    try:
        out = subprocess.run(["amixer", "get", "Master"], capture_output=True,
                             text=True, check=False).stdout
        found = re.findall(r"\[(\d+)%\]", out)
        if found:
            return int(found[-1])
    except OSError:
        pass
    return 50


def set_master_volume(pct):
    try:
        subprocess.run(["amixer", "-q", "sset", "Master", f"{int(pct)}%"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                       check=False)
    except OSError:
        pass


# ---------------------------------------------------------------------- player
class RadioPlayer:
    """Toca WAV via aplay em streaming, com pausa, avanço e progresso."""

    def __init__(self):
        self.index = 0
        self.playing = False
        self.paused = False
        self.position = 0.0
        self.duration = 0.0
        self._proc = None
        self._thread = None
        self._stop = False
        self._resume = threading.Event()
        self._resume.set()
        self._on_end = None

    def set_on_end(self, callback):
        self._on_end = callback

    @staticmethod
    def path(index):
        return os.path.join(RADIO_DIR, TRACKS[index % len(TRACKS)][2])

    def play(self, index=None):
        self.stop()
        if index is not None:
            self.index = index % len(TRACKS)
        path = self.path(self.index)
        try:
            with wave.open(path, "rb") as wf:
                sr = wf.getframerate()
                ch = wf.getnchannels()
                sw = wf.getsampwidth()
                frames = wf.getnframes()
        except (OSError, wave.Error):
            return False
        if sw != 2:
            return False
        self.duration = frames / float(sr or 1)
        self.position = 0.0
        self.playing = True
        self.paused = False
        self._stop = False
        self._resume.set()
        cmd = ["aplay", "-q", "-t", "raw", "-f", "S16_LE",
               "-r", str(sr), "-c", str(ch), "-"]
        try:
            self._proc = subprocess.Popen(
                cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL)
        except OSError:
            self.playing = False
            return False
        self._thread = threading.Thread(target=self._feed, args=(path, sr, ch, sw),
                                        daemon=True)
        self._thread.start()
        return True

    def _feed(self, path, sr, ch, sw):
        chunk = 1024
        chunk_dur = chunk / float(sr)
        next_time = time.monotonic()
        played = 0
        with wave.open(path, "rb") as wf:
            while not self._stop:
                if self.paused:
                    self._resume.wait()
                    if self._stop:
                        break
                    next_time = time.monotonic()
                data = wf.readframes(chunk)
                if not data:
                    break
                try:
                    self._proc.stdin.write(data)
                except (BrokenPipeError, ValueError, AttributeError):
                    break
                played += chunk
                self.position = played / float(sr)
                next_time += chunk_dur
                delay = next_time - time.monotonic()
                if delay > 0:
                    time.sleep(delay)
                else:
                    next_time = time.monotonic()
        try:
            self._proc.stdin.close()
        except (OSError, ValueError, AttributeError):
            pass
        try:
            self._proc.wait(timeout=3)
        except (OSError, subprocess.TimeoutExpired):
            pass
        if not self._stop:
            self.playing = False
            if self._on_end:
                GLib.idle_add(self._on_end)

    def toggle_pause(self):
        if not self.playing:
            self.play()
            return
        self.paused = not self.paused
        if self.paused:
            self._resume.clear()
        else:
            self._resume.set()

    def stop(self):
        self._stop = True
        self._resume.set()
        proc = self._proc
        if proc:
            try:
                if proc.stdin:
                    proc.stdin.close()
            except (OSError, ValueError):
                pass
            try:
                proc.terminate()
            except OSError:
                pass
        thread = self._thread
        if thread and thread.is_alive() and thread is not threading.current_thread():
            thread.join(timeout=1.5)
        self._proc = None
        self._thread = None
        self.playing = False
        self.paused = False
        self.position = 0.0

    def next(self):
        self.play(self.index + 1)

    def prev(self):
        self.play(self.index - 1)


# --------------------------------------------------------------------- widget
class CyberRadio:
    def __init__(self):
        self.player = RadioPlayer()
        self.player.set_on_end(self._auto_next)
        self._eq_phase = 0.0
        self._loading_volume = True

        self.win = Gtk.Window(title="Night City Radio")
        self.win.set_decorated(False)
        self.win.set_resizable(False)
        self.win.set_skip_taskbar_hint(True)
        self.win.set_skip_pager_hint(True)
        self.win.set_keep_below(True)
        self.win.set_accept_focus(False)
        self.win.stick()
        try:
            self.win.set_type_hint(Gdk.WindowTypeHint.DESKTOP)
        except Exception:  # noqa: BLE001
            pass

        self.win.connect("destroy", Gtk.main_quit)
        self.win.add_events(Gdk.EventMask.BUTTON_PRESS_MASK)
        self.win.connect("button-press-event", self._on_click)

        self._load_css()
        self._build()
        self._build_menu()
        self._refresh()

        GLib.timeout_add_seconds(1, self._tick_clock)
        GLib.timeout_add(500, self._tick_progress)
        GLib.timeout_add(140, self._animate_eq)

    # ---------------------------------------------------------------- aparência
    def _load_css(self):
        provider = Gtk.CssProvider()
        provider.load_from_data(CSS.encode("utf-8"))
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(), provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)

    def _label(self, text="", cls=None):
        lbl = Gtk.Label(label=text)
        lbl.set_xalign(0)
        if cls:
            lbl.get_style_context().add_class(cls)
        return lbl

    def _build(self):
        panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        panel.get_style_context().add_class("panel")

        # Cabeçalho amarelo (arrasta a janela)
        header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        header.get_style_context().add_class("header")
        header.add_events(Gdk.EventMask.BUTTON_PRESS_MASK)
        header.connect("button-press-event", self._on_header_press)
        title = self._label("▚ NIGHT CITY RADIO", "title")
        title.set_hexpand(True)
        header.pack_start(title, True, True, 0)
        header.pack_end(self._label("FM 2077", "badge"), False, False, 0)
        panel.pack_start(header, False, False, 0)

        # Subcabeçalho
        sub = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        sub.get_style_context().add_class("subheader")
        tag = self._label("SIGNAL // NIGHT CITY", "tag")
        tag.set_hexpand(True)
        self.lbl_clock = self._label("--:--:--", "clock")
        sub.pack_start(tag, True, True, 0)
        sub.pack_end(self.lbl_clock, False, False, 0)
        panel.pack_start(sub, False, False, 0)

        # Corpo
        body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        body.get_style_context().add_class("body")

        head = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        st = self._label("NOW PLAYING", "section-title")
        st.set_hexpand(True)
        self.lbl_num = self._label("01/05", "section-num")
        head.pack_start(st, True, True, 0)
        head.pack_end(self.lbl_num, False, False, 0)
        body.pack_start(head, False, False, 0)

        self.lbl_title = self._label("--", "track-title")
        body.pack_start(self.lbl_title, False, False, 0)
        self.lbl_sub = self._label("--", "track-sub")
        body.pack_start(self.lbl_sub, False, False, 0)

        eqrow = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        self.lbl_eq = self._label("▁▁▁▁▁▁▁▁▁▁", "eq off")
        self.lbl_eq.set_hexpand(True)
        self.lbl_time = self._label("00:00 / 00:00", "time")
        eqrow.pack_start(self.lbl_eq, True, True, 0)
        eqrow.pack_end(self.lbl_time, False, False, 0)
        body.pack_start(eqrow, False, False, 0)

        self.bar = Gtk.ProgressBar()
        self.bar.set_show_text(False)
        body.pack_start(self.bar, False, False, 0)

        # Controles
        controls = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
        self.btn_prev = self._ctrl("◀◀", self._on_prev, "Anterior")
        self.btn_play = self._ctrl("▶", self._on_play, "Reproduzir / pausar", "play")
        self.btn_next = self._ctrl("▶▶", self._on_next, "Próxima")
        self.btn_stop = self._ctrl("■", self._on_stop, "Parar")
        for btn in (self.btn_prev, self.btn_play, self.btn_next, self.btn_stop):
            controls.pack_start(btn, False, False, 0)

        volbox = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=4)
        volbox.pack_start(self._label("VOL", "vol-label"), False, False, 0)
        self.scale = Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, 0, 100, 5)
        self.scale.set_size_request(78, -1)
        self.scale.set_draw_value(False)
        self.scale.set_value(master_volume())
        self.scale.connect("value-changed", self._on_volume)
        volbox.pack_start(self.scale, True, True, 0)
        controls.pack_end(volbox, False, False, 0)
        body.pack_start(controls, False, False, 0)
        self._loading_volume = False

        # Divisor
        divider = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=2)
        divider.get_style_context().add_class("divider")
        accent = Gtk.Box()
        accent.get_style_context().add_class("line-accent")
        accent.set_size_request(42, 2)
        rest = Gtk.Box()
        rest.get_style_context().add_class("line-dim")
        rest.set_hexpand(True)
        divider.pack_start(accent, False, False, 0)
        divider.pack_start(rest, True, True, 0)
        body.pack_start(divider, False, False, 0)

        # Playlist
        phead = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        pt = self._label("PLAYLIST", "section-title")
        pt.set_hexpand(True)
        phead.pack_start(pt, True, True, 0)
        phead.pack_end(self._label(f"{len(TRACKS)} TRACKS", "section-num"), False, False, 0)
        body.pack_start(phead, False, False, 0)

        self.listbox = Gtk.ListBox()
        self.listbox.set_selection_mode(Gtk.SelectionMode.NONE)
        self.listbox.connect("row-activated", self._on_row)
        self.rows = []
        for i, (name, sub_, filename) in enumerate(TRACKS):
            row = Gtk.ListBoxRow()
            box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
            num = self._label(f"{i + 1:02d}", "pl-num")
            ttl = self._label(name, "pl-title")
            ttl.set_hexpand(True)
            dur = self._label(mmss(wav_duration(os.path.join(RADIO_DIR, filename))), "pl-dur")
            box.pack_start(num, False, False, 0)
            box.pack_start(ttl, True, True, 0)
            box.pack_end(dur, False, False, 0)
            row.add(box)
            self.listbox.add(row)
            self.rows.append(row)
        body.pack_start(self.listbox, False, False, 0)

        panel.pack_start(body, False, False, 0)

        # Rodapé
        footer = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        footer.get_style_context().add_class("footer")
        self.lbl_status = self._label("◌ STANDBY", "left")
        self.lbl_status.set_hexpand(True)
        footer.pack_start(self.lbl_status, True, True, 0)
        footer.pack_end(self._label("aplay // X11", "right"), False, False, 0)
        panel.pack_start(footer, False, False, 0)

        self.win.add(panel)

    def _ctrl(self, text, handler, tip, cls=None):
        btn = Gtk.Button(label=text)
        btn.set_relief(Gtk.ReliefStyle.NONE)
        btn.get_style_context().add_class("ctrl")
        if cls:
            btn.get_style_context().add_class(cls)
        btn.set_tooltip_text(tip)
        btn.connect("clicked", handler)
        return btn

    def _build_menu(self):
        self.menu = Gtk.Menu()
        for label, handler in (
            ("Reproduzir / pausar", lambda *_: self._on_play(None)),
            ("Próxima faixa", lambda *_: self._on_next(None)),
            ("Faixa anterior", lambda *_: self._on_prev(None)),
            ("Parar", lambda *_: self._on_stop(None)),
        ):
            item = Gtk.MenuItem(label=label)
            item.connect("activate", handler)
            self.menu.append(item)
        self.menu.append(Gtk.SeparatorMenuItem())
        quit_item = Gtk.MenuItem(label="Sair")
        quit_item.connect("activate", lambda *_: Gtk.main_quit())
        self.menu.append(quit_item)
        self.menu.show_all()

    def _on_click(self, _widget, event):
        if event.button == 3:
            self.menu.popup_at_pointer(event)
        return False

    def _on_header_press(self, _widget, event):
        if event.button == 1:
            try:
                self.win.begin_move_drag(event.button, int(event.x_root),
                                         int(event.y_root), event.time)
            except Exception:  # noqa: BLE001
                pass
        return False

    # ------------------------------------------------------------------ ações
    def _on_play(self, _btn):
        self.player.toggle_pause()
        self._refresh()

    def _on_next(self, _btn):
        self.player.next()
        self._refresh()

    def _on_prev(self, _btn):
        self.player.prev()
        self._refresh()

    def _on_stop(self, _btn):
        self.player.stop()
        self._refresh()

    def _on_row(self, _listbox, row):
        index = self.rows.index(row) if row in self.rows else 0
        self.player.play(index)
        self._refresh()

    def _on_volume(self, scale):
        if self._loading_volume:
            return
        set_master_volume(scale.get_value())

    def _auto_next(self):
        self.player.play(self.player.index + 1)
        self._refresh()
        return False

    # ------------------------------------------------------------------- dados
    def _refresh(self):
        p = self.player
        name, sub_, filename = TRACKS[p.index]
        self.lbl_title.set_text(name)
        self.lbl_sub.set_text(sub_)
        self.lbl_num.set_text(f"{p.index + 1:02d}/{len(TRACKS):02d}")
        self.lbl_time.set_text(f"{mmss(p.position)} / {mmss(p.duration or wav_duration(RadioPlayer.path(p.index)))}")
        self.btn_play.set_label("▮▮" if p.paused else "▶")

        ctx = self.btn_play.get_style_context()
        if p.playing and not p.paused:
            self.lbl_status.set_text("● ON AIR")
            ctx.add_class("play")
        elif p.paused:
            self.lbl_status.set_text("▮▮ PAUSED")
            ctx.remove_class("play")
        else:
            self.lbl_status.set_text("◌ STANDBY")
            ctx.add_class("play")
        self.lbl_status.get_style_context().remove_class("on")
        if p.playing and not p.paused:
            self.lbl_status.get_style_context().add_class("on")

        for i, row in enumerate(self.rows):
            rctx = row.get_style_context()
            if i == p.index:
                rctx.add_class("active")
            else:
                rctx.remove_class("active")

        self.bar.get_style_context().remove_class("paused")
        if p.paused:
            self.bar.get_style_context().add_class("paused")
        self.lbl_eq.get_style_context().remove_class("off")
        if not p.playing or p.paused:
            self.lbl_eq.get_style_context().add_class("off")

    def _tick_clock(self):
        self.lbl_clock.set_text(time.strftime("%H:%M:%S"))
        return True

    def _tick_progress(self):
        p = self.player
        if p.playing:
            dur = p.duration or 1.0
            self.bar.set_fraction(min(1.0, p.position / dur))
            self.lbl_time.set_text(f"{mmss(p.position)} / {mmss(dur)}")
        return True

    def _animate_eq(self):
        p = self.player
        if p.playing and not p.paused:
            self._eq_phase += 0.22
            chars = "▁▂▃▄▅▆▇█"
            bars = []
            for i in range(10):
                v = (1.0 + 3.6 * (0.5 + 0.5 * math.sin(self._eq_phase + i * 0.9)))
                bars.append(chars[min(7, int(v))])
            self.lbl_eq.set_text("".join(bars))
        else:
            self.lbl_eq.set_text("▁▁▁▁▁▁▁▁▁▁")
        return True

    # -------------------------------------------------------------- posição
    def _place(self):
        screen = self.win.get_screen()
        geo = screen.get_monitor_geometry(screen.get_primary_monitor())
        w, h = self.win.get_size()
        self.win.move(geo.x + MARGIN_X, geo.y + geo.height - h - MARGIN_BOTTOM)
        return False

    def run(self):
        self.win.show_all()
        GLib.idle_add(self._place)
        Gtk.main()


def main():
    lock = open(LOCK_FILE, "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return 0  # já existe uma instância rodando
    app = CyberRadio()
    app.run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
````

### 14.5 Usar e personalizar

- Botões: `◀◀` anterior, `▶`/`▮▮` play/pause, `▶▶` próxima, `■` parar.
- Clique em uma faixa da playlist para tocá-la.
- O volume da rádio usa o canal ALSA `Master` (o mesmo do volumeicon).
- Para adicionar músicas, coloque o WAV em
  `~/.local/share/sounds/cyberpunk/radio/` e acrescente a entrada em `TRACKS`
  no início de `cyber-radio-widget` (título, subtítulo e arquivo).
- A rádio inicia em **STANDBY**: ela só toca depois de clicar em `▶`.

---

*Fim do documento.*

