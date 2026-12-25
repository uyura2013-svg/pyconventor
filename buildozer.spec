[app]
title = PY to APK
package.name = pytoapk
package.domain = app.uyura2013
version = 1.0.0
source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,atlas,txt,json
requirements = python3,kivy
orientation = portrait
fullscreen = 0
android.minapi = 24
android.api = 35
android.ndk = 29
android.ndk_api = 24
android.archs = arm64-v8a
android.skip_update = True
android.build_tools_version = 35.0.0
android.accept_sdk_license = True
p4a.branch = develop

[buildozer]
log_level = 2
warn_on_root = 0
