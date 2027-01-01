#!/usr/bin/env python3
"""Builds the Mac Freeware site (https://macfreeware.github.io) into the folder above tools/.

  python3 -I tools/build.py

English pages at /, Turkish at /tr/. Each app gets a page with schema.org SoftwareApplication
and FAQPage data; sitemap.xml, robots.txt and llms.txt are written too. FAQ and alternatives
text comes from tools/faq.py, the same text as in the app READMEs.
"""
import html
import json
import os
import re
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from faq import DATA as FAQ  # noqa: E402

BASE = "https://macfreeware.github.io"
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUTHOR = "Rafet SAPANCI"
GITLAB = "https://gitlab.com/freeware2"
GITHUB = "https://github.com/macfreeware"

APPS = [
    {
        "id": "macmonitor", "name": "MacMonitor", "gl": "macmonitor", "gh": "MacMonitor",
        "download": "https://gitlab.com/freeware2/macmonitor/-/releases/permalink/latest/downloads/MacMonitor.pkg",
        "file": "pkg", "macos": "13", "macos_name": "Ventura",
        "category": "UtilitiesApplication",
        "tagline": {"en": "Menu bar CPU, RAM, network, disk and battery monitor", "tr": "Menü çubuğu CPU, RAM, ağ, disk ve pil izleyici"},
        "summary": {
            "en": "MacMonitor is a free, open-source macOS menu bar app that shows live CPU, RAM and network speed, with per-core load, memory breakdown, top processes, network usage history, free disk space and a long battery history one click away.",
            "tr": "MacMonitor, menü çubuğunda canlı CPU, RAM ve ağ hızını gösteren ücretsiz ve açık kaynak bir macOS uygulamasıdır; tek tıkla çekirdek yükleri, bellek dağılımı, en çok kaynak kullanan işlemler, ağ kullanım geçmişi, disk boşluğu ve uzun süreli pil geçmişi açılır.",
        },
        "features": {
            "en": [
                "Live CPU, RAM and network speed in the menu bar, each shown or hidden as you like, refreshed every 0.5 to 5 seconds",
                "Values turn red when CPU or RAM crosses your alert threshold",
                "Per-core load (efficiency and performance cores) and 60-second history graphs",
                "Memory split into App, Wired, Compressed and Free/Cached, as in Activity Monitor, plus swap",
                "Top six processes by CPU or memory",
                "Free, used and total space for every mounted disk, as Finder counts it",
                "Network tab: download and upload speed in MB/s or Mbit/s, daily to monthly usage, charts kept for 400 days",
                "Battery tab: charge, time remaining, power draw in watts, health and cycle count",
                "Battery history chart for 1 hour, 24 hours, 7 days, 30 days or 90 days, recorded once a minute; macOS shows only 24 hours",
                "Charging, plugged-in and screen-on time in the chart, with separate history windows and a list of charging sessions",
                "About 0.1% CPU and 40 MB of memory with the panel closed; connects only for an optional daily update check",
                "Updates itself from GitLab when you approve; your battery history is kept",
            ],
            "tr": [
                "Menü çubuğunda canlı CPU, RAM ve ağ hızı; her biri ayrı açılıp kapanır, 0,5 ile 5 saniye arası yenileme",
                "CPU ya da RAM uyarı eşiğini aşınca değer kırmızıya döner",
                "Çekirdek başına yük (verimlilik ve performans çekirdekleri) ve 60 saniyelik geçmiş grafikleri",
                "Etkinlik Monitörü'ndeki gibi Uygulamalar, Bağlı, Sıkıştırılmış ve Boş/Önbellek olarak bellek dağılımı ve takas alanı",
                "CPU'ya ya da belleğe göre en çok kaynak kullanan altı işlem",
                "Bağlı her diskin Finder'daki gibi hesaplanan boş, kullanılan ve toplam alanı",
                "Ağ sekmesi: MB/s ya da Mbit/s olarak indirme ve yükleme hızı, günlükten aylığa kullanım, 400 gün saklanan grafikler",
                "Pil sekmesi: şarj, kalan süre, watt olarak güç tüketimi, pil sağlığı ve döngü sayısı",
                "1 saat, 24 saat, 7 gün, 30 gün ya da 90 günlük pil geçmişi grafiği, dakikada bir kayıt; macOS yalnızca 24 saat gösterir",
                "Grafikte şarj, prizde ve ekran açık süreleri; ayrı geçmiş pencereleri ve şarj oturumları listesi",
                "Panel kapalıyken yaklaşık %0,1 CPU ve 40 MB bellek; yalnızca isteğe bağlı günlük güncelleme denetimi için bağlanır",
                "Onayınızla GitLab'dan kendini günceller; pil geçmişiniz korunur",
            ],
        },
        "shots": {
            "en": [("macmonitor-menubar.png", "MacMonitor in a light and a dark menu bar"),
                   ("macmonitor-overview.png", "Overview tab: CPU, cores and memory"),
                   ("macmonitor-disk.png", "Disk tab: free, used and total space"),
                   ("macmonitor-network.png", "Network tab: speed, usage and history chart"),
                   ("macmonitor-battery.png", "Battery tab: charge, history chart, health and cycles")],
            "tr": [("macmonitor-menubar.png", "Açık ve koyu menü çubuğunda MacMonitor"),
                   ("macmonitor-overview-tr.png", "Genel Bakış sekmesi: CPU, çekirdekler ve bellek"),
                   ("macmonitor-disk-tr.png", "Disk sekmesi: boş, kullanılan ve toplam alan"),
                   ("macmonitor-network-tr.png", "Ağ sekmesi: hız, kullanım ve geçmiş grafiği"),
                   ("macmonitor-battery-tr.png", "Pil sekmesi: şarj, geçmiş grafiği, sağlık ve döngü")],
        },
    },
    {
        "id": "maccalendar", "name": "MacCalendar", "gl": "maccalendar", "gh": "MacCalendar",
        "download": "https://gitlab.com/freeware2/maccalendar/-/releases/permalink/latest/downloads/MacCalendar.pkg",
        "file": "pkg", "macos": "13", "macos_name": "Ventura",
        "category": "UtilitiesApplication",
        "tagline": {"en": "Menu bar calendar and world clock", "tr": "Menü çubuğu takvimi ve dünya saati"},
        "summary": {
            "en": "MacCalendar is a free, open-source macOS menu bar calendar with a dual world clock and country flags, a month view, quick notes for any day and more than 400 cities.",
            "tr": "MacCalendar, ülke bayraklı çift dünya saati, aylık takvim, güne özel hızlı notlar ve 400'den fazla şehir sunan ücretsiz ve açık kaynak bir macOS menü çubuğu takvimidir.",
        },
        "features": {
            "en": [
                "Date and time in the menu bar in several formats, with an optional second city",
                "Dual clock with country flags, for example 🇹🇷 20:04 🇯🇵 02:04, in seven layouts, with city codes if you like",
                "Your local time can stay on the right, after the second city",
                "Month calendar that opens on today, with a Today button and month and year picker; weeks start on Monday or Sunday",
                "Quick notes for any day, marked on the calendar",
                "More than 400 cities and time zones, with custom labels",
                "English, Turkish or the system language; launch at login",
                "Almost no CPU use when idle, about 0.05%",
                "Updates itself from GitLab when you approve",
            ],
            "tr": [
                "Menü çubuğunda farklı biçimlerde tarih ve saat, isteğe bağlı ikinci şehir",
                "Ülke bayraklı çift saat, örneğin 🇹🇷 20:04 🇯🇵 02:04; isterseniz şehir kodlarıyla, yedi dizilim",
                "Yerel saat, ikinci şehirden sonra en sağda durabilir",
                "Her açılışta bugünü gösteren aylık takvim, Bugün düğmesi, ay ve yıl seçimi; hafta Pazartesi ya da Pazar başlar",
                "Her gün için takvimde işaretlenen hızlı notlar",
                "400'den fazla şehir ve saat dilimi, özel etiketler",
                "Türkçe, İngilizce ya da sistem dili; oturum açılışında başlatma",
                "Boştayken neredeyse hiç CPU kullanmaz, yaklaşık %0,05",
                "Onayınızla GitLab'dan kendini günceller",
            ],
        },
        "shots": {
            "en": [("maccalendar-menubar.png", "MacCalendar in the menu bar: date, Turkey and Japan times with flags"),
                   ("maccalendar-calendar.png", "Calendar window with the second clock and quick notes")],
            "tr": [("maccalendar-menubar.png", "Menü çubuğunda MacCalendar: tarih, bayraklarla Türkiye ve Japonya saati"),
                   ("maccalendar-calendar.png", "İkinci saat ve hızlı notlarla takvim penceresi")],
        },
    },
    {
        "id": "macrar", "name": "MacRAR", "gl": "macrar", "gh": "MacRAR",
        "download": "https://gitlab.com/freeware2/macrar/-/releases/permalink/latest/downloads/MacRAR.pkg",
        "file": "pkg", "macos": "15", "macos_name": "Sequoia",
        "category": "UtilitiesApplication",
        "tagline": {"en": "WinRAR-style archive manager", "tr": "WinRAR tarzı arşiv yöneticisi"},
        "summary": {
            "en": "MacRAR is a free, open-source, WinRAR-style archive manager for macOS: open, extract and create RAR, ZIP, 7Z and TAR archives, with a Finder right-click menu.",
            "tr": "MacRAR, macOS için ücretsiz ve açık kaynak, WinRAR tarzı bir arşiv yöneticisidir: RAR, ZIP, 7Z ve TAR arşivlerini açar, çıkarır ve oluşturur; Finder sağ tık menüsüyle gelir.",
        },
        "features": {
            "en": [
                "Look inside RAR, ZIP, 7Z and TAR archives without extracting them",
                "Extract everything or a selection, or drag items to the Finder or to a folder or drive in the sidebar",
                "Multi-part RAR archives are listed in full and extracted once",
                "Create RAR5/RAR4 (with RARLAB's rar), ZIP with AES-256, 7Z and TAR archives, including TAR.ZST",
                "Finder right-click menu: compress to RAR or ZIP, extract, open",
                "Test, merge and compare archives; edit RAR and ZIP archives",
                "Several windows: each archive opened from the Finder gets its own, and files can be dragged between them",
                "Back and forward between folders and archives with buttons, ⌘[ and ⌘], a mouse's side buttons or a three-finger swipe",
                "Installs a Mac app found inside a ZIP, RAR or 7Z archive in Applications",
                "Password manager backed by the macOS Keychain",
                "Updates itself from GitLab and can notify you about a new version",
            ],
            "tr": [
                "RAR, ZIP, 7Z ve TAR arşivlerinin içine çıkarmadan bakma",
                "Tümünü ya da seçilenleri çıkarma; öğeleri Finder'a ya da kenar çubuğundaki bir klasöre veya diske sürükleme",
                "Çok parçalı RAR arşivlerini eksiksiz listeleme ve tek seferde çıkarma",
                "RAR5/RAR4 (RARLAB'ın rar aracıyla), AES-256 parolalı ZIP, 7Z ve TAR.ZST dahil TAR oluşturma",
                "Finder sağ tık menüsü: RAR ya da ZIP olarak sıkıştır, çıkar, aç",
                "Arşivleri sınama, birleştirme ve karşılaştırma; RAR ve ZIP düzenleme",
                "Birden çok pencere: Finder'dan açılan her arşiv kendi penceresinde açılır, pencereler arasında dosya sürüklenebilir",
                "Klasörler ve arşivler arasında düğmelerle, ⌘[ ve ⌘] ile, farenin yan düğmeleriyle ya da üç parmakla kaydırarak geri ve ileri gitme",
                "ZIP, RAR ya da 7Z içindeki Mac uygulamasını Uygulamalar'a kurma",
                "macOS Anahtar Zinciri'ni kullanan parola yöneticisi",
                "GitLab'dan kendini günceller, yeni sürümü bildirimle haber verebilir",
            ],
        },
        "shots": {
            "en": [("macrar-main.png", "MacRAR main window browsing a folder of archives"),
                   ("macrar-finder.png", "MacRAR items in the Finder right-click menu")],
            "tr": [("macrar-main.png", "Arşiv klasörünü gösteren MacRAR ana penceresi"),
                   ("macrar-finder.png", "Finder sağ tık menüsünde MacRAR")],
        },
    },
    {
        "id": "maczilla", "name": "MacZilla", "gl": "maczilla", "gh": "MacZilla",
        "download": "https://gitlab.com/freeware2/maczilla/-/releases/permalink/latest/downloads/MacZilla.zip",
        "file": "zip", "macos": "14", "macos_name": "Sonoma",
        "category": "DeveloperApplication",
        "tagline": {"en": "FTP, FTPS and SFTP client", "tr": "FTP, FTPS ve SFTP istemcisi"},
        "summary": {
            "en": "MacZilla is a free, open-source, native FTP, FTPS and SFTP client for macOS in the spirit of FileZilla: two panes, tabs, a transfer queue, folder sync and a Site Manager.",
            "tr": "MacZilla, macOS için FileZilla tarzı, ücretsiz ve açık kaynak, yerel bir FTP, FTPS ve SFTP istemcisidir: iki panel, sekmeler, aktarım kuyruğu, klasör eşitleme ve Site Yöneticisi.",
        },
        "features": {
            "en": [
                "Two panes, tabs with their own connection and server log, and drag and drop",
                "FTP, explicit and implicit FTPS, and SFTP through macOS's own ssh",
                "Concurrent transfer queue with speed limits, retry and progress on the Dock icon",
                "Asks before quitting while transfers are running or queued",
                "Edit a remote file in any Mac editor; every save is uploaded",
                "Quick Look for local and remote files; rename, delete and change permissions on the server",
                "Folder comparison and one-click synchronizing that deletes nothing; file times are kept",
                "Site Manager with groups and bookmarks; passwords in the Keychain",
                "Imports sites, bookmarks and passwords from FileZilla",
                "Light and dark appearance; updates itself from GitLab when you approve",
            ],
            "tr": [
                "İki panel, her birinin ayrı bağlantısı ve sunucu günlüğü olan sekmeler, sürükle bırak",
                "FTP, açık ve örtük FTPS, macOS'un kendi ssh aracıyla SFTP",
                "Hız sınırlı ve yeniden denemeli eşzamanlı aktarım kuyruğu; ilerleme Dock simgesinde görünür",
                "Süren ya da bekleyen aktarım varken çıkmadan önce sorma",
                "Uzak dosyayı istediğiniz Mac düzenleyicisinde düzenleme; her kayıt sunucuya yüklenir",
                "Yerel ve uzak dosyalarda Hızlı Bakış; sunucuda yeniden adlandırma, silme ve izin değiştirme",
                "Klasör karşılaştırma ve hiçbir şey silmeden tek tıkla eşitleme; dosya tarihleri korunur",
                "Gruplu ve yer imli Site Yöneticisi; parolalar Anahtar Zinciri'nde",
                "FileZilla'dan site, yer imi ve parola içe aktarma",
                "Açık ve koyu görünüm; onayınızla GitLab'dan kendini günceller",
            ],
        },
        "shots": {
            "en": [("maczilla-main.png", "MacZilla main window with two panes, a comparison and the transfer queue"),
                   ("maczilla-sites.png", "MacZilla Site Manager with groups")],
            "tr": [("maczilla-main.png", "İki panel, karşılaştırma ve aktarım kuyruğuyla MacZilla ana penceresi"),
                   ("maczilla-sites.png", "Gruplu MacZilla Site Yöneticisi")],
        },
    },
    {
        "id": "macexplorer", "name": "MacExplorer", "gl": "macexplorer", "gh": "MacExplorer",
        "download": "https://gitlab.com/freeware2/macexplorer/-/releases/permalink/latest/downloads/MacExplorer.zip",
        "file": "zip", "macos": "15", "macos_name": "Sequoia",
        "category": "UtilitiesApplication",
        "tagline": {"en": "Windows Explorer-style file manager", "tr": "Windows Gezgini tarzı dosya yöneticisi"},
        "summary": {
            "en": "MacExplorer is a free, open-source, Windows Explorer-style file manager for macOS: tabs, dual pane, real Cut and Paste, a preview pane, SFTP and FTP right in the window, and Android phones over USB.",
            "tr": "MacExplorer, macOS için ücretsiz ve açık kaynak, Windows Gezgini tarzı bir dosya yöneticisidir: sekmeler, çift panel, gerçek Kes ve Yapıştır, önizleme bölmesi, pencerenin içinde SFTP ile FTP ve USB ile bağlı Android telefonlar.",
        },
        "features": {
            "en": [
                "Tabs in every pane and dual pane (F9); tabs move between panes and windows and can have a colour",
                "Bookmarks in the sidebar that follow a folder when it is moved or renamed on the same disk",
                "Give folders a colour, an icon or an emoji, visible only in MacExplorer",
                "Address bar with steps like Explorer, and Windows column and menu names",
                "Real Cut, Copy and Paste that also works with Finder's clipboard",
                "Copy and move with progress, Replace / Skip / Keep both, and Undo / Redo for every file operation",
                "Icon, List and Details views with thumbnails, a preview pane (Alt+P) and Quick Look",
                "Optional folder sizes in the Size column, calculated in the background and sortable",
                "Search that also looks through subfolders in the background",
                "SFTP, FTP, FTPES and FTPS in the pane; SMB, WebDAV, AFP and NFS mounted as disks",
                "Android phones over USB: copy both ways, delete, rename and thumbnails; just choose File transfer on the phone, no Android File Transfer needed",
                "Browse ZIP, RAR, 7Z, TAR, CAB and LHA archives like folders, also in new tabs",
                "Opens password-protected and multi-part RAR archives when the free MacRAR is installed",
                "Mount ISO and DMG images and create new ones from a folder",
                "Windows keyboard behaviour by default, Mac behaviour optional; function key bar",
                "Works with the free MacNote++ editor: F4 edits files in it and F3 can open them read-only",
                "19 themes with light and dark colours; updates itself from GitLab",
            ],
            "tr": [
                "Her panelde sekmeler ve çift panel (F9); sekmeler paneller ve pencereler arasında taşınır, renk alabilir",
                "Kenar çubuğunda, klasör aynı diskte taşınınca ya da adı değişince onu izleyen yer imleri",
                "Klasörlere yalnızca MacExplorer'da görünen renk, simge ya da emoji verme",
                "Gezgin'deki gibi adımlı adres çubuğu, Windows sütun ve menü adları",
                "Finder panosuyla da çalışan gerçek Kes, Kopyala ve Yapıştır",
                "İlerleme penceresi, Değiştir / Atla / İkisini de sakla ve tüm dosya işlemleri için Geri Al / Yinele",
                "Küçük resimli Simge, Liste ve Ayrıntılar görünümleri, önizleme bölmesi (Alt+P) ve Hızlı Bakış",
                "İsteğe bağlı olarak Boyut sütununda klasör boyutları; arka planda hesaplanır, boyuta göre sıralanabilir",
                "Alt klasörleri de arka planda tarayan arama",
                "Panelde SFTP, FTP, FTPES ve FTPS; disk olarak bağlanan SMB, WebDAV, AFP ve NFS",
                "USB ile Android telefon: iki yönlü kopyalama, silme, yeniden adlandırma ve küçük resimler; telefonda Dosya aktarımı'nı seçmek yeterli, Android File Transfer gerekmez",
                "ZIP, RAR, 7Z, TAR, CAB ve LHA arşivlerinde klasör gibi gezinme, arşivleri yeni sekmede açma",
                "Ücretsiz MacRAR kuruluysa parolalı ve çok parçalı RAR arşivlerini de açma",
                "ISO ve DMG bağlama, klasörden yenisini oluşturma",
                "Varsayılan olarak Windows klavye davranışı, isteğe bağlı Mac davranışı; işlev tuşu çubuğu",
                "Ücretsiz MacNote++ düzenleyiciyle çalışır: F4 dosyaları onunla düzenler, F3 salt okunur açabilir",
                "Açık ve koyu renkli 19 tema; GitLab'dan kendini günceller",
            ],
        },
        "shots": {
            "en": [("macexplorer-main.png", "MacExplorer main window with bookmarks, coloured tabs and two panes"),
                   ("macexplorer-folders.png", "Folders with colours, symbols and emoji, and the Folder appearance menu"),
                   ("macexplorer-preview.png", "Preview pane showing a selected photo and its details"),
                   ("macexplorer-archive-dark.png", "Dark appearance with a 7Z archive open as a folder")],
            "tr": [("macexplorer-main.png", "Yer imleri, renkli sekmeleri ve iki paneliyle MacExplorer ana penceresi"),
                   ("macexplorer-folders.png", "Renkli, simgeli ve emojili klasörler ve Klasör görünümü menüsü"),
                   ("macexplorer-preview.png", "Seçili fotoğrafı ve bilgilerini gösteren önizleme bölmesi"),
                   ("macexplorer-archive-dark.png", "Klasör gibi açılmış 7Z arşiviyle koyu görünüm")],
        },
    },
    {
        "id": "macnotepp", "name": "MacNote++", "gl": "macnotepp", "gh": "macnotepp",
        "download": "https://gitlab.com/freeware2/macnotepp/-/releases/permalink/latest/downloads/MacNotePP.zip",
        "file": "zip", "macos": "14", "macos_name": "Sonoma",
        "category": "DeveloperApplication",
        "tagline": {"en": "Text, code and hex editor", "tr": "Metin, kod ve hex düzenleyici"},
        "summary": {
            "en": "MacNote++ is a free, open-source, native text, code and hex editor for macOS: tabs, syntax highlighting, multiple cursors, file compare and large-file support.",
            "tr": "MacNote++, macOS için ücretsiz ve açık kaynak, yerel bir metin, kod ve hex düzenleyicidir: sekmeler, sözdizimi renklendirme, çoklu imleç, dosya karşılaştırma ve büyük dosya desteği.",
        },
        "features": {
            "en": [
                "Tabs you can drag to reorder, pin and lock as read-only",
                "Syntax highlighting for 22 languages, detected from the file name and content",
                "G-code for 3D printers and CNC machines, with layers and tool changes in the function list",
                "Multiple cursors, each with its own selection, and rectangular selection",
                "Column editor for inserting text and number sequences",
                "Find, replace and mark with regular expressions, in a document, all open tabs or a folder",
                "Side-by-side compare with changes marked inside the line",
                "Hex editor with multi-byte selection and a data inspector for integers and floats",
                "Large files open in a safe preview; hex view reads even a 1 GB file from disk as you scroll",
                "Reopens your tabs at the next launch, including text you have not saved yet",
                "Keeps encodings and line endings, and detects files changed by other apps",
                "Line tools, bookmarks, macros, function list and minimap",
                "Markdown preview on its own or next to the text, separate for each tab",
                "Print preview with PDF output",
                "JSON and SQL formatting, Base64 and URL encoding, MD5 and SHA-256",
                "Mac, Windows or combined keyboard shortcuts, and a customizable toolbar with icons up to twice the size",
                "Can be made the default app for the file types you choose",
                "Four editor themes; updates itself from GitLab",
            ],
            "tr": [
                "Sürükleyerek sıralanan, sabitlenebilen ve salt okunur kilitlenebilen sekmeler",
                "Dosya adı ve içeriğinden algılanan 22 dil için sözdizimi renklendirme",
                "3D yazıcı ve CNC tezgâhları için G-code; katmanlar ve takım değişimleri fonksiyon listesinde",
                "Her biri kendi seçimine sahip çoklu imleçler ve dikdörtgen seçim",
                "Metin ve sayı dizisi eklemek için sütun düzenleyici",
                "Belgede, tüm açık sekmelerde ya da klasörde düzenli ifadeyle bulma, değiştirme ve işaretleme",
                "Satır içi değişiklikleri gösteren yan yana karşılaştırma",
                "Çoklu bayt seçimi ve tam sayı, ondalıklı sayı denetçisi olan hex düzenleyici",
                "Büyük dosyalar güvenli önizlemeyle açılır; hex görünümü 1 GB'lık dosyayı bile siz kaydırdıkça diskten okur",
                "Sekmeler, henüz kaydetmediğiniz metinlerle birlikte sonraki açılışta geri gelir",
                "Kodlamaları ve satır sonlarını korur, başka uygulamaların değiştirdiği dosyaları algılar",
                "Satır araçları, yer imleri, makrolar, fonksiyon listesi ve kod haritası",
                "Tek başına ya da metnin yanında açılan, her sekmede ayrı Markdown önizleme",
                "PDF çıktılı baskı önizleme",
                "JSON ve SQL biçimlendirme, Base64 ve URL kodlama, MD5 ve SHA-256",
                "Mac, Windows ya da birleşik klavye kısayolları; simgeleri iki katına kadar büyüyen, özelleştirilebilir araç çubuğu",
                "Seçtiğiniz dosya türleri için varsayılan uygulama yapılabilir",
                "Dört editör teması; GitLab'dan kendini günceller",
            ],
        },
        "shots": {
            "en": [("macnotepp-main.png", "MacNote++ main window with multiple cursors, workspace folder, minimap and function list"),
                   ("macnotepp-markdown.png", "Markdown source and its live preview side by side"),
                   ("macnotepp-compare.png", "Two files compared side by side"),
                   ("macnotepp-hex-dark.png", "Dark appearance: hex editor with selected bytes and the data inspector"),
                   ("macnotepp-large-file.png", "A 1 GB file open in the safe preview")],
            "tr": [("macnotepp-main.png", "Çoklu imleç, çalışma klasörü, kod haritası ve fonksiyon listesiyle MacNote++ ana penceresi"),
                   ("macnotepp-markdown.png", "Yan yana Markdown kaynağı ve canlı önizlemesi"),
                   ("macnotepp-compare.png", "Yan yana karşılaştırılan iki dosya"),
                   ("macnotepp-hex-dark.png", "Koyu görünüm: seçili baytlar ve veri denetçisiyle hex düzenleyici"),
                   ("macnotepp-large-file.png", "Güvenli önizlemede açılmış 1 GB dosya")],
        },
    },
    {
        "id": "macpdf", "name": "MacPdf", "gl": "macpdf", "gh": "macpdf",
        "download": "https://gitlab.com/freeware2/macpdf/-/releases/permalink/latest/downloads/MacPdf.zip",
        "file": "zip", "macos": "14", "macos_name": "Sonoma",
        "category": "UtilitiesApplication",
        "tagline": {"en": "PDF reader and markup tool", "tr": "PDF okuyucu ve işaretleme aracı"},
        "summary": {
            "en": "MacPdf is a free, open-source, native PDF reader and markup tool for macOS: tabs, a dual view, highlights, sticky notes and text boxes, deleting content from pages, night and sepia reading modes and a customizable toolbar.",
            "tr": "MacPdf, macOS için ücretsiz ve açık kaynak, yerel bir PDF okuyucu ve işaretleme aracıdır: sekmeler, ikili görünüm, vurgulama, yapışkan notlar ve metin kutuları, sayfadan içerik silme, gece ve sepya okuma modları ve özelleştirilebilir araç çubuğu.",
        },
        "features": {
            "en": [
                "Tabs, and a dual view where each pane has its own tabs, for two PDFs or two places in one PDF",
                "Page thumbnails and bookmarks in a resizable sidebar",
                "Remembers the page and zoom of every PDF and the tabs that were open",
                "Night and sepia reading modes that leave the file unchanged",
                "Highlight, underline and strikethrough in six colors",
                "Sticky notes and text boxes typed directly on the page",
                "Delete text, pictures, shapes or marks from a page; the content is removed, not just covered",
                "Finds recurring headers, footers and page numbers and deletes them from the pages you choose",
                "View, edit or remove document information: title, author, keywords, dates and XMP metadata",
                "Text selection that works across tables and columns",
                "Region copy: frame a diagram or table and copy it as a 300 dpi image",
                "Zoom to an area, fit page or width, and ⌘ + scroll wheel zoom at the pointer",
                "Save selected pages as a separate PDF, append another PDF, rotate pages",
                "Print at a chosen scale, fit to the paper or fill it, with automatic rotation",
                "Every change can be undone and is written into the PDF only when you save",
                "Customizable toolbar with larger buttons for big displays",
                "Light and dark appearance; updates itself from GitLab",
            ],
            "tr": [
                "Sekmeler ve her bölmenin kendi sekmeleri olan ikili görünüm: iki PDF ya da aynı PDF'in iki yeri",
                "Boyutu ayarlanabilen kenar çubuğunda sayfa küçük resimleri ve yer imleri",
                "Her PDF'in sayfasını ve yakınlaştırmasını, açık sekmeleri hatırlar",
                "Dosyayı değiştirmeyen gece ve sepya okuma modları",
                "Altı renkte vurgulama, altını çizme ve üstünü çizme",
                "Yapışkan notlar ve doğrudan sayfaya yazılan metin kutuları",
                "Sayfadan yazı, resim, şekil ya da işaret silme; içerik yalnızca örtülmez, sayfadan çıkar",
                "Tekrarlanan üst ve alt bilgileri, sayfa numaralarını bulup seçtiğiniz sayfalardan silme",
                "Belge bilgilerini görme, düzenleme ya da silme: başlık, yazar, anahtar kelimeler, tarihler ve XMP meta verisi",
                "Tablolarda ve sütunlarda da çalışan metin seçimi",
                "Bölge kopyalama: bir çizimi ya da tabloyu çerçeveleyip 300 dpi resim olarak kopyalayın",
                "Alana yakınlaştırma, sayfaya ya da genişliğe sığdırma, imlecin olduğu yere ⌘ + kaydırma tekerleğiyle yakınlaştırma",
                "Seçili sayfaları ayrı PDF olarak kaydetme, başka bir PDF ekleme, sayfa döndürme",
                "Seçilen ölçekte, kâğıda sığdırarak ya da kâğıdı doldurarak, otomatik döndürmeyle yazdırma",
                "Her değişiklik geri alınabilir ve yalnızca kaydettiğinizde PDF'e yazılır",
                "Büyük ekranlar için daha büyük düğmeleri olan özelleştirilebilir araç çubuğu",
                "Açık ve koyu görünüm; GitLab'dan kendini günceller",
            ],
        },
        "shots": {
            "en": [("macpdf-main.png", "MacPdf with page thumbnails, highlights, a sticky note and a text box"),
                   ("macpdf-delete.png", "The Delete tool with the parts of a drawing picked on the page"),
                   ("macpdf-dual.png", "Dual view: two PDFs side by side, each pane with its own tabs"),
                   ("macpdf-night-dark.png", "Dark appearance with the night reading mode")],
            "tr": [("macpdf-main.png", "Sayfa küçük resimleri, vurgulamalar, yapışkan not ve metin kutusuyla MacPdf"),
                   ("macpdf-delete.png", "Sayfadaki bir çizimin parçaları seçiliyken Sil aracı"),
                   ("macpdf-dual.png", "İkili görünüm: her bölmenin kendi sekmeleriyle yan yana iki PDF"),
                   ("macpdf-night-dark.png", "Gece okuma moduyla koyu görünüm")],
        },
    },
]

# Turkish accusative form of each name, as in the app READMEs; the default adds "'ı".
TR_ACC = {"MacZilla": "MacZilla'yı", "MacPdf": "MacPdf'i"}

# Home page: newest first. Add new apps at the end of APPS. The first four were added together and keep their order.
HOME_ORDER = APPS[:3:-1] + APPS[:4]

T = {
    "en": {
        "site_title": "Mac Freeware",
        "site_tag": "Small, free and open-source tools for macOS",
        "intro": "Every app here started because something on my own Mac was missing, slow or awkward. Once a tool made my daily work easier, I shared it: free, with its source code, under the GNU GPL.",
        "apps": "Apps",
        "download": "Download",
        "details": "Details",
        "common": "What they have in common",
        "common_items": [
            "<b>Free and open source</b> under the GNU GPL, version 3 or later. No ads, no accounts, no in-app purchases.",
            "<b>Native Mac apps</b> written in Swift and SwiftUI; no Electron. They run on Apple Silicon and Intel Macs.",
            "<b>In English and Turkish.</b>",
        ],
        "install": "Before you install",
        "install_text": "The apps are not notarized by Apple (that needs a paid developer account), so macOS blocks them the first time. Allow each app once in <b>System Settings ▸ Privacy &amp; Security ▸ Open Anyway</b>. Every release lists a SHA-256 checksum.",
        "features": "Features",
        "screens": "Screenshots",
        "faq": "Frequently asked questions",
        "req": "Requirements",
        "req_text": "macOS {v} {n} or later · Apple Silicon and Intel",
        "free": "Free · Open source (GPL-3.0)",
        "source": "Source code",
        "releases": "All releases",
        "readme": "Full documentation",
        "home": "All apps",
        "other": "Türkçe",
        "footer": "Independent projects by {a}. Not affiliated with Apple or with the other apps named on this site; those names belong to their owners.",
        "dl_label": "Download {name} for macOS ({f})",
    },
    "tr": {
        "site_title": "Mac Freeware",
        "site_tag": "macOS için küçük, ücretsiz ve açık kaynak araçlar",
        "intro": "Buradaki her uygulama, kendi Mac'imde bir şey eksik, yavaş ya da zahmetli olduğu için başladı. Bir araç günlük işimi kolaylaştırınca onu paylaştım: ücretsiz, kaynak koduyla birlikte, GNU GPL lisansıyla.",
        "apps": "Uygulamalar",
        "download": "İndir",
        "details": "Ayrıntılar",
        "common": "Ortak özellikleri",
        "common_items": [
            "GNU GPL sürüm 3 ya da sonrası ile <b>ücretsiz ve açık kaynak</b>. Reklam, hesap ya da uygulama içi satın alma yok.",
            "Swift ve SwiftUI ile yazılmış <b>yerel Mac uygulamaları</b>; Electron yok. Apple Silicon ve Intel Mac'lerde çalışır.",
            "<b>Türkçe ve İngilizce.</b>",
        ],
        "install": "Kurmadan önce",
        "install_text": "Uygulamalar Apple onayından (notarization) geçmedi; bunun için ücretli geliştirici hesabı gerekiyor. Bu yüzden macOS ilk açılışta engeller. Her uygulamaya <b>Sistem Ayarları ▸ Gizlilik ve Güvenlik ▸ Yine de Aç</b> ile bir kez izin verin. Her sürümde SHA-256 değeri yayımlanır.",
        "features": "Özellikler",
        "screens": "Ekran görüntüleri",
        "faq": "Sık sorulan sorular",
        "req": "Gereksinimler",
        "req_text": "macOS {v} {n} veya üstü · Apple Silicon ve Intel",
        "free": "Ücretsiz · Açık kaynak (GPL-3.0)",
        "source": "Kaynak kod",
        "releases": "Tüm sürümler",
        "readme": "Ayrıntılı belgeler",
        "home": "Tüm uygulamalar",
        "other": "English",
        "footer": "{a} tarafından geliştirilen bağımsız projeler. Apple ile ya da bu sitede adı geçen diğer uygulamalarla bağlantılı değildir; bu adlar sahiplerine aittir.",
        "dl_label": "{name_acc} macOS için indir ({f})",
    },
}


def png_size(name):
    with open(os.path.join(OUT, "assets", "img", name), "rb") as f:
        head = f.read(24)
    return struct.unpack(">II", head[16:24])


def figure(name, alt, up):
    """Screenshots are 2x captures: show them at half their pixel size; wide strips span the row."""
    w, h = png_size(name)
    wide = " wide" if w > 2 * h or w >= 1600 else ""
    return (f'<figure class="shot{wide}"><img src="{up}assets/img/{name}" width="{w // 2}" height="{h // 2}" '
            f'alt="{esc(alt)}" loading="lazy" decoding="async"><figcaption>{esc(alt)}</figcaption></figure>')


def esc(s):
    return html.escape(s, quote=True)


def md_inline(s, app, lang):
    """Minimal Markdown for the FAQ answers: code, bold, links."""
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    readme = f"{GITLAB}/{app['gl']}/-/blob/main/README{'.tr' if lang == 'tr' else ''}.md"
    s = re.sub(r"\[([^\]]+)\]\(#([^)]+)\)", lambda m: f'<a href="{readme}#{m.group(2)}">{m.group(1)}</a>', s)
    return s


def plain(s):
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return s


def parse_faq(app, lang):
    text = FAQ[app["name"]][lang]["faq"]
    parts = re.split(r"\n### ", "\n" + text.split("\n", 1)[1])
    qa, note = [], ""
    for p in parts[1:]:
        q, a = p.split("\n", 1)
        a = a.strip()
        m = re.search(r"\n*<sub>(.*)</sub>\s*$", a, re.S)
        if m:
            note = m.group(1).strip()
            a = a[:m.start()].strip()
        qa.append((q.strip(), a))
    return qa, note


def url(lang, app=None):
    prefix = "/tr" if lang == "tr" else ""
    return f"{BASE}{prefix}/{app['id']}/" if app else f"{BASE}{prefix}/"


def rel(lang, app=None, depth=0):
    """Relative link from a page at the given depth below its language root."""
    up = "../" * depth
    return f"{up}{app['id']}/" if app else (up or "./")


def page(lang, title, desc, canonical, alt_url, body, jsonld, depth_to_root):
    t = T[lang]
    other = "en" if lang == "tr" else "tr"
    css = "../" * depth_to_root + "assets/style.css"
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="{lang}" href="{canonical}">
<link rel="alternate" hreflang="{other}" href="{alt_url}">
<link rel="alternate" hreflang="x-default" href="{canonical if lang == 'en' else alt_url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta name="color-scheme" content="light dark">
<link rel="stylesheet" href="{css}">
{ld}
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="{('../' * depth_to_root + ('tr/' if lang == 'tr' else '')) or './'}">{esc(t['site_title'])}</a>
<nav><a href="{alt_url}" hreflang="{other}" lang="{other}">{esc(t['other'])}</a></nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer class="wrap foot">
<p>{t['footer'].format(a=esc(AUTHOR))}</p>
<p><a href="{GITLAB}">GitLab</a> · <a href="{GITHUB}">GitHub</a></p>
</footer>
</body>
</html>
"""


def app_jsonld(app, lang, qa):
    t = T[lang]
    return [
        {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": app["name"],
            "description": app["summary"][lang],
            "applicationCategory": app["category"],
            "operatingSystem": f"macOS {app['macos']} or later",
            "url": url(lang, app),
            "downloadUrl": app["download"],
            "image": f"{BASE}/assets/img/{app['id']}-icon.png",
            "screenshot": [f"{BASE}/assets/img/{f}" for f, _ in app["shots"][lang]],
            "featureList": app["features"][lang],
            "isAccessibleForFree": True,
            "license": "https://www.gnu.org/licenses/gpl-3.0.html",
            "inLanguage": ["en", "tr"],
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "author": {"@type": "Person", "name": AUTHOR},
            "sameAs": [f"{GITLAB}/{app['gl']}", f"{GITHUB}/{app['gh']}"],
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
                for q, a in qa
            ],
        },
    ]


def build_app(app, lang):
    t = T[lang]
    qa, note = parse_faq(app, lang)
    alt = FAQ[app["name"]][lang]["alt"]
    other = "en" if lang == "tr" else "tr"
    gl_readme = f"{GITLAB}/{app['gl']}/-/blob/main/README{'.tr' if lang == 'tr' else ''}.md"
    shots = "\n".join(figure(f, a, "../" + ("../" if lang == "tr" else "")) for f, a in app["shots"][lang])
    feats = "\n".join(f"<li>{esc(x)}</li>" for x in app["features"][lang])
    faqs = "\n".join(f"<details><summary><h3>{esc(q)}</h3></summary><p>{md_inline(a, app, lang)}</p></details>" for q, a in qa)
    img = f'../{"../" if lang == "tr" else ""}assets/img/{app["id"]}-icon.png'
    body = f"""
<p class="crumb"><a href="../">{esc(t['home'])}</a></p>
<section class="hero app">
<img class="icon" src="{img}" width="112" height="112" alt="{esc(app['name'])} icon">
<div>
<h1>{esc(app['name'])}</h1>
<p class="tag">{esc(app['tagline'][lang])}</p>
<p class="lead">{esc(app['summary'][lang])}</p>
<p class="alt">{alt}</p>
<p class="actions"><a class="btn" href="{app['download']}">{esc(t['dl_label'].format(name=app['name'], name_acc=TR_ACC.get(app['name'], app['name'] + "'ı"), f=app['file']))}</a></p>
<p class="meta">{esc(t['free'])} · {esc(t['req_text'].format(v=app['macos'], n=app['macos_name']))}</p>
<p class="links"><a href="{gl_readme}">{esc(t['readme'])}</a> · <a href="{GITLAB}/{app['gl']}/-/releases">{esc(t['releases'])}</a> · <a href="{GITLAB}/{app['gl']}">{esc(t['source'])}: GitLab</a> · <a href="{GITHUB}/{app['gh']}">GitHub</a></p>
</div>
</section>
<section><h2>{esc(t['features'])}</h2><ul class="feats">{feats}</ul></section>
<section><h2>{esc(t['screens'])}</h2><div class="shots">{shots}</div></section>
<section><h2>{esc(t['faq'])}</h2><div class="faq">{faqs}</div>
<p class="note">{esc(note)}</p></section>
<section><h2>{esc(t['install'])}</h2><p>{t['install_text']}</p></section>
"""
    title = (f"{app['name']} – {app['tagline'][lang]} for macOS (free)" if lang == "en"
             else f"{app['name']} – {app['tagline'][lang]} (macOS, ücretsiz)")
    return page(lang, title, app["summary"][lang], url(lang, app), url(other, app), body, app_jsonld(app, lang, qa), 1 if lang == "en" else 2)


def build_index(lang):
    t = T[lang]
    other = "en" if lang == "tr" else "tr"
    prefix = "" if lang == "en" else "../"
    cards = []
    for app in HOME_ORDER:
        cards.append(f"""<article class="card">
<a href="{app['id']}/"><img class="icon" src="{prefix}assets/img/{app['id']}-icon.png" width="80" height="80" alt="{esc(app['name'])} icon"></a>
<h3><a href="{app['id']}/">{esc(app['name'])}</a></h3>
<p class="tag">{esc(app['tagline'][lang])}</p>
<p>{esc(app['summary'][lang])}</p>
<p class="alt">{FAQ[app['name']][lang]['alt']}</p>
<p class="actions"><a class="btn" href="{app['download']}">{esc(t['download'])} ({app['file']})</a> <a class="btn ghost" href="{app['id']}/">{esc(t['details'])}</a></p>
</article>""")
    common = "".join(f"<li>{x}</li>" for x in t["common_items"])
    body = f"""
<section class="hero"><div>
<h1>{esc(t['site_title'])}</h1>
<p class="tag">{esc(t['site_tag'])}</p>
<p class="lead">{esc(t['intro'])}</p>
</div></section>
<section><h2>{esc(t['apps'])}</h2><div class="grid">{''.join(cards)}</div></section>
<section><h2>{esc(t['common'])}</h2><ul class="feats">{common}</ul></section>
<section><h2>{esc(t['install'])}</h2><p>{t['install_text']}</p></section>
"""
    jsonld = [
        {"@context": "https://schema.org", "@type": "WebSite", "name": t["site_title"], "url": url(lang), "inLanguage": lang,
         "description": t["site_tag"]},
        {"@context": "https://schema.org", "@type": "ItemList", "name": t["apps"],
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": url(lang, a), "name": a["name"]} for i, a in enumerate(HOME_ORDER)]},
    ]
    title = f"{t['site_title']} – {t['site_tag']}"
    return page(lang, title, t["site_tag"] + ": " + ", ".join(a["name"] for a in HOME_ORDER) + ".", url(lang), url(other), body, jsonld, 0 if lang == "en" else 1)


def llms_txt():
    lines = ["# Mac Freeware", "",
             "> Small, free and open-source (GPL-3.0) native macOS apps by " + AUTHOR + ", written in Swift and SwiftUI. "
             "They run on Apple Silicon and Intel Macs and have English and Turkish interfaces. No ads, no accounts, no in-app purchases.", "",
             "## Apps", ""]
    for a in APPS:
        lines.append(f"- [{a['name']}]({url('en', a)}): {a['summary']['en']} Free alternative to: {plain(re.sub(r'<[^>]+>', '', FAQ[a['name']]['en']['alt']))} Requires macOS {a['macos']}+. Download: {a['download']}")
    lines += ["", "## Source code and documentation", ""]
    for a in APPS:
        lines.append(f"- [{a['name']} README]({GITLAB}/{a['gl']}/-/raw/main/README.md): full documentation, install steps and FAQ (GitLab; mirror: {GITHUB}/{a['gh']})")
    lines += ["", "## Optional", "", f"- [Türkçe site]({BASE}/tr/): the same pages in Turkish", f"- [GitLab group]({GITLAB})", f"- [GitHub organization]({GITHUB})", ""]
    return "\n".join(lines)


CSS = """:root{--bg:#fbfbfd;--fg:#1d1d1f;--muted:#6e6e73;--card:#fff;--line:#e3e3e8;--accent:#0a66d8;--accent-fg:#fff;--alt:#f2f6fc}
@media (prefers-color-scheme:dark){:root{--bg:#141416;--fg:#f2f2f4;--muted:#a1a1a8;--card:#1f1f23;--line:#2f2f35;--accent:#4c9bff;--accent-fg:#0b0b0d;--alt:#1b2230}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
a{color:var(--accent)}.wrap{max-width:980px;margin:0 auto;padding:0 20px}
.top{border-bottom:1px solid var(--line);background:var(--card)}.top .wrap{display:flex;justify-content:space-between;align-items:center;height:56px}
.brand{font-weight:700;color:var(--fg);text-decoration:none;font-size:18px}
h1{font-size:40px;line-height:1.1;margin:0 0 6px}h2{font-size:24px;margin:44px 0 14px}h3{font-size:18px;margin:0}
.hero{display:flex;gap:28px;align-items:flex-start;padding:40px 0 8px}.hero .icon{flex:none;border-radius:22%}
.tag{color:var(--muted);font-size:18px;margin:0 0 12px}.lead{font-size:18px;margin:0 0 12px}
.alt{background:var(--alt);border-radius:10px;padding:10px 14px;margin:0 0 16px}
.btn{display:inline-block;background:var(--accent);color:var(--accent-fg);padding:10px 18px;border-radius:999px;text-decoration:none;font-weight:600;margin:0 8px 8px 0}
.btn.ghost{background:transparent;color:var(--accent);border:1px solid var(--accent)}
.meta{color:var(--muted);margin:4px 0}.links{font-size:15px}.crumb{margin:20px 0 0;font-size:15px}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px}.card .icon{border-radius:22%}.card h3{font-size:22px;margin-top:8px}.card h3 a{color:var(--fg);text-decoration:none}
.feats{padding-left:20px}.feats li{margin:6px 0}
.shots{display:flex;flex-wrap:wrap;gap:22px;justify-content:center;align-items:flex-start}.shot{margin:0;flex:0 1 auto;max-width:100%}.shot.wide{flex-basis:100%}.shot img{max-width:100%;height:auto;display:block;margin:0 auto}
figcaption{color:var(--muted);font-size:14px;text-align:center;margin-top:6px}
.faq details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:0 0 10px}
.faq summary{cursor:pointer;list-style:none}.faq summary::-webkit-details-marker{display:none}.faq summary h3{display:inline}
.faq summary::before{content:"+";display:inline-block;width:1.2em;color:var(--accent);font-weight:700}.faq details[open] summary::before{content:"–"}
.faq p{margin:10px 0 2px}.note{color:var(--muted);font-size:13px}
code{font:14px ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--alt);padding:1px 5px;border-radius:5px}
.foot{color:var(--muted);font-size:14px;border-top:1px solid var(--line);margin-top:56px;padding-top:18px;padding-bottom:40px}
@media (max-width:720px){h1{font-size:32px}.hero{flex-direction:column;gap:16px;padding-top:28px}.grid{grid-template-columns:1fr}}
"""


def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write("assets/style.css", CSS)
    urls = []
    for lang in ("en", "tr"):
        base = "" if lang == "en" else "tr/"
        write(f"{base}index.html", build_index(lang))
        urls.append(url(lang))
        for app in APPS:
            write(f"{base}{app['id']}/index.html", build_app(app, lang))
            urls.append(url(lang, app))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write("llms.txt", llms_txt())
    write(".nojekyll", "")
    write("404.html", page("en", "Page not found – Mac Freeware", "Page not found", BASE + "/", BASE + "/tr/",
                           '<section class="hero"><div><h1>Page not found</h1><p><a href="/">Mac Freeware apps</a> · <a href="/tr/">Türkçe</a></p></div></section>', [], 0))
    print("built", len(urls), "pages into", OUT)


if __name__ == "__main__":
    main()
