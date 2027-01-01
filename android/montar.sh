#!/usr/bin/env bash
# Crea trabajo/apk/Juegos-Ambar.apk. Necesita (Ubuntu): aapt zipalign apksigner dalvik-exchange libandroid-23-java y un JDK.
# La clave (android/clave.jks) NO va en el repositorio, que es público. Sin la misma clave, una APK nueva no se instala encima de la anterior.
set -euo pipefail; cd "$(dirname "$0")/.."; J=/usr/lib/android-sdk/platforms/android-23/android.jar; CL=android/clave.jks; PA="${CLAVE:-juegosambar}"
if [ ! -f $CL ]; then [ "${1:-}" = "--clave-nueva" ] || { echo "Falta $CL. Copia la tuya ahí, o usa --clave-nueva si es la primera vez."; exit 1; }; keytool -genkeypair -keystore $CL -storepass "$PA" -keypass "$PA" -alias k -keyalg RSA -keysize 2048 -validity 12000 -dname "CN=Juegos Ambar" 2>/dev/null; fi
node fuentes/herramientas/version.mjs; mkdir -p trabajo; O=$(mktemp -d trabajo/apk-XXXXXX); mkdir -p "$O/c" "$O/assets/web" trabajo/apk
tail -n +2 archivos.txt | cut -d' ' -f2- | while read -r f; do mkdir -p "$O/assets/web/$(dirname "$f")"; cp "$f" "$O/assets/web/$f"; done; cp archivos.txt "$O/assets/web/"
javac -nowarn -encoding UTF-8 -source 8 -target 8 -bootclasspath $J -d "$O/c" android/src/com/heiviel/juegosambar/*.java 2>&1 | grep -vE "JAVA_TOOL|warning|^Note" || true
[ -f "$O/c/com/heiviel/juegosambar/Main.class" ] || { echo "No compila"; exit 1; }
dalvik-exchange --dex --min-sdk-version=26 --output="$O/classes.dex" "$O/c"
aapt package -f -M android/AndroidManifest.xml -S android/res -A "$O/assets" -I $J -F "$O/u.apk"; (cd "$O" && aapt add u.apk classes.dex >/dev/null); zipalign -f 4 "$O/u.apk" "$O/a.apk"
apksigner sign --ks $CL --ks-pass "pass:$PA" --v4-signing-enabled false --out trabajo/apk/Juegos-Ambar.apk "$O/a.apk"; apksigner verify --min-sdk-version 26 trabajo/apk/Juegos-Ambar.apk; ls -l trabajo/apk/Juegos-Ambar.apk | awk '{print $5/1e6" MB"}'
