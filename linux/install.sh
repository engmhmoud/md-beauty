#!/bin/sh
# Make md-beauty (installed as an app in Edge) the program that opens .md files on Linux.
set -eu

here=$(cd "$(dirname "$0")" && pwd)
bin="$HOME/.local/bin"
apps="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
app_id=hjhmmajaobjapfflihakldkbhaebmeji

mkdir -p "$bin" "$apps"
install -m 755 "$here/md-beauty-open" "$bin/md-beauty-open"
cat > "$apps/md-beauty-viewer.desktop" <<EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=md-beauty
Comment=Open markdown files in the md-beauty app
Exec="$bin/md-beauty-open" %F
Icon=msedge-$app_id-Default
MimeType=text/markdown;text/x-markdown;
Terminal=false
Categories=Utility;TextTools;
StartupWMClass=crx__$app_id
EOF
xdg-mime default md-beauty-viewer.desktop text/markdown text/x-markdown
echo "Done: .md files now open in md-beauty."
