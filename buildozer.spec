[app]

title = WiFiGuard SL
package.name = wifiguardsl
package.domain = lk.wifiguardsl

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,json
source.exclude_dirs = .git,.venv,tests,reports,__pycache__

version = 0.1.0

requirements = python3,kivy
android.permissions = ACCESS_WIFI_STATE,CHANGE_WIFI_STATE,ACCESS_FINE_LOCATION

orientation = portrait
fullscreen = 0

android.api = 36
android.ndk = 29

android.add_gradle_repositories = "maven { url 'https://maven-central.storage-download.googleapis.com/maven2/' }"
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True

p4a.branch = develop
p4a.bootstrap = sdl2

[buildozer]

log_level = 2
warn_on_root = 1
