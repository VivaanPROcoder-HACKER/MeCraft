
[app]

title = MeCraft
package.name = mecraft
package.domain = org.vivaan
source.dir = .
source.include_exts = py,png,jpg
version = 1.0

requirements = python3,pygame-ce

orientation = landscape
fullscreen = 1

android.api = 34
android.minapi = 23
android.ndk_api = 23
android.accept_sdk_license = True
android.archs = arm64-v8a

p4a.local_recipes = ./p4a-recipes

[buildozer]
log_level = 2
warn_on_root = 0
