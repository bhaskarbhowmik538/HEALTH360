
[app]
title = HEALTH360
package.name = health360
package.domain = org.health360

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf

version = 0.1.0
requirements = python3==3.12.10,hostpython3==3.12.10,kivy

orientation = portrait
fullscreen = 0

android.api = 35
android.ndk = 25b
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

p4a.branch = master

[buildozer]
log_level = 2
warn_on_root = 1
