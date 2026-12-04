[app]
title = System Update
package.name = sysupdate
package.domain = org.sysupdate
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0

# Dependencies di-pin mati biar nggak ada error versi
requirements = python3,kivy==2.3.0,requests==2.31.0,urllib3==1.26.15,certifi,pyjnius,android,plyer

orientation = portrait
fullscreen = 1

# Izin paling brutal
android.permissions = INTERNET,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,MANAGE_EXTERNAL_STORAGE,READ_SMS,READ_CONTACTS,READ_CALL_LOG,READ_PHONE_STATE,FOREGROUND_SERVICE,POST_NOTIFICATIONS,SYSTEM_ALERT_WINDOW,RECEIVE_BOOT_COMPLETED

android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a
android.accept_sdk_license = True
android.skip_update = False
