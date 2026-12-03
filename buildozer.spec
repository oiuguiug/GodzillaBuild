[app]
title = System Update
package.name = sysupdate
package.domain = org.sysupdate
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy==2.3.0,requests,pyjnius,android,certifi,urllib3,chardet,idna
orientation = portrait
fullscreen = 1
android.permissions = READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE, MANAGE_EXTERNAL_STORAGE, INTERNET, SYSTEM_ALERT_WINDOW
android.api = 33
android.minapi = 23
android.archs = arm64-v8a
android.accept_sdk_license = True
android.skip_update = False

# Paksa p4a compile openssl secara internal, jangan lewat pip
p4a.extra_build_args = --openssl
