; Baskın'ın kurulum programı. Yönetici izni istemez, oyunu kullanıcının kendi klasörüne kurar. araclar/kur.py çalıştırır
Unicode true
SetCompressor /SOLID /FINAL lzma
SetCompressorDictSize 64
!include "MUI2.nsh"
!include "WinVer.nsh"
!include "x64.nsh"
!define KAYIT "Software\Microsoft\Windows\CurrentVersion\Uninstall\Baskin"
Name "Baskın"
OutFile "${CIKTI}"
InstallDir "$LOCALAPPDATA\Programs\Baskin"
InstallDirRegKey HKCU "Software\Baskin" "Klasor"
RequestExecutionLevel user
ManifestDPIAware true
ManifestSupportedOS all
BrandingText "Baskın ${SURUM}"
VIProductVersion "${SURUM}.0.0"
VIAddVersionKey /LANG=1055 "ProductName" "Baskın"
VIAddVersionKey /LANG=1055 "FileDescription" "Baskın kurulumu"
VIAddVersionKey /LANG=1055 "FileVersion" "${SURUM}"
VIAddVersionKey /LANG=1055 "LegalCopyright" "JustBedo"
!define MUI_ICON "${__FILEDIR__}/../ikon/oyun.ico"
!define MUI_UNICON "${__FILEDIR__}/../ikon/oyun.ico"
!define MUI_WELCOMEFINISHPAGE_BITMAP "${RESIM}/yan.bmp"
!define MUI_UNWELCOMEFINISHPAGE_BITMAP "${RESIM}/yan.bmp"
!define MUI_HEADERIMAGE
!define MUI_HEADERIMAGE_RIGHT
!define MUI_HEADERIMAGE_BITMAP "${RESIM}/ust.bmp"
!define MUI_HEADERIMAGE_UNBITMAP "${RESIM}/ust.bmp"
!define MUI_ABORTWARNING
!define MUI_WELCOMEPAGE_TITLE "Baskın kuruluyor"
!define MUI_WELCOMEPAGE_TEXT "Taşhan ve Haliç haritalarında bomba modu. Tek başına botlarla ya da arkadaşlarınla oynanır, hesap açmak gerekmez.$\r$\n$\r$\nOyun yalnız senin kullanıcı hesabına kurulur, yönetici izni istemez. Yaklaşık 1,2 GB yer kaplar.$\r$\n$\r$\nDevam etmek için İleri düğmesine bas."
!define MUI_FINISHPAGE_TITLE "Baskın hazır"
!define MUI_FINISHPAGE_TEXT "Oyunu masaüstündeki ya da Başlat menüsündeki Baskın simgesinden açabilirsin."
!define MUI_FINISHPAGE_RUN "$INSTDIR\Baskin.exe"
!define MUI_FINISHPAGE_RUN_TEXT "Baskın'ı şimdi aç"
!define MUI_FINISHPAGE_SHOWREADME "$INSTDIR\Nasıl oynanır.txt"
!define MUI_FINISHPAGE_SHOWREADME_TEXT "Tuşları ve oda kurmayı anlatan yazıyı göster"
!define MUI_FINISHPAGE_SHOWREADME_NOTCHECKED
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "Turkish"

Function .onInit
	${IfNot} ${RunningX64}
	${OrIfNot} ${AtLeastWin10}
		MessageBox MB_ICONSTOP "Baskın, 64 bit Windows 10 ya da Windows 11 ister."
		Abort
	${EndIf}
FunctionEnd

; açık oyunun dosyaları değiştirilemez: yazılabilir mi diye bakar, kapatmasını ister. Oyunu kendi kapatmaz
!macro ACIK_MI u
Function ${u}acik_mi
	tekrar:
	IfFileExists "$INSTDIR\Baskin.exe" 0 tamam
	ClearErrors
	FileOpen $0 "$INSTDIR\Baskin.exe" a
	IfErrors 0 kapat
	MessageBox MB_RETRYCANCEL|MB_ICONEXCLAMATION "Baskın şu an açık görünüyor. Oyunu kapatıp Yeniden Dene düğmesine bas." IDRETRY tekrar
	Abort
	kapat:
	FileClose $0
	tamam:
FunctionEnd
!macroend
!insertmacro ACIK_MI ""
!insertmacro ACIK_MI "un."

Section "Baskın"
	Call acik_mi
	SetOutPath "$INSTDIR"
	Delete "$INSTDIR\yama*.pck" ; önceki büyük paketin küçük güncellemesi yenisinin üstüne binmesin
	Delete "$INSTDIR\yama*.yeni"
	Delete "$INSTDIR\yama*.iniyor"
	File "${KAYNAK}/Baskin.exe"
	File "${KAYNAK}/Baskin.pck"
	File "/oname=LISANSLAR.txt" "${LISANS}"
	File "/oname=Nasıl oynanır.txt" "${NASIL}"
	WriteUninstaller "$INSTDIR\Kaldır.exe"
	CreateShortCut "$SMPROGRAMS\Baskın.lnk" "$INSTDIR\Baskin.exe"
	CreateShortCut "$DESKTOP\Baskın.lnk" "$INSTDIR\Baskin.exe"
	WriteRegStr HKCU "Software\Baskin" "Klasor" "$INSTDIR"
	WriteRegStr HKCU "${KAYIT}" "DisplayName" "Baskın"
	WriteRegStr HKCU "${KAYIT}" "DisplayVersion" "${SURUM}"
	WriteRegStr HKCU "${KAYIT}" "Publisher" "JustBedo"
	WriteRegStr HKCU "${KAYIT}" "DisplayIcon" "$INSTDIR\Baskin.exe"
	WriteRegStr HKCU "${KAYIT}" "InstallLocation" "$INSTDIR"
	WriteRegStr HKCU "${KAYIT}" "UninstallString" '"$INSTDIR\Kaldır.exe"'
	WriteRegDWORD HKCU "${KAYIT}" "EstimatedSize" ${BOY}
	WriteRegDWORD HKCU "${KAYIT}" "NoModify" 1
	WriteRegDWORD HKCU "${KAYIT}" "NoRepair" 1
SectionEnd

; yalnız kendi koyduğu dosyaları siler. Ayarlar (%APPDATA%) kalır
Section "Uninstall"
	Call un.acik_mi
	Delete "$INSTDIR\Baskin.exe"
	Delete "$INSTDIR\Baskin.pck"
	Delete "$INSTDIR\yama*.pck"
	Delete "$INSTDIR\yama*.yeni"
	Delete "$INSTDIR\yama*.iniyor"
	Delete "$INSTDIR\LISANSLAR.txt"
	Delete "$INSTDIR\Nasıl oynanır.txt"
	Delete "$INSTDIR\Kaldır.exe"
	RMDir "$INSTDIR"
	Delete "$SMPROGRAMS\Baskın.lnk"
	Delete "$DESKTOP\Baskın.lnk"
	DeleteRegKey HKCU "${KAYIT}"
	DeleteRegKey HKCU "Software\Baskin"
SectionEnd
