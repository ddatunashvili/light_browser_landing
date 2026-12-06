# "How it works": the architecture of Light Browser, drawn from its source code
# (src/*.cpp, src/*.h, src/lbai.mjs, linux/). Every diagram is hand-built inline SVG:
# a wide variant for desktop and a vertical one for phones, toggled in architecture.css.
# Every label goes through L(en, ka, ru).
from core import esc, href, page_head, cta_band

SLUG = "architecture/"


# ---------------------------------------------------------------- svg helpers
def _lines(s):
    return list(s) if isinstance(s, (list, tuple)) else [s]

def txt(x, y, s, cls="dg-t", anchor=None, lh=16):
    a = f' text-anchor="{anchor}"' if anchor else ""
    ls = _lines(s)
    if len(ls) == 1:
        return f'<text x="{x}" y="{y}" class="{cls}"{a}>{esc(ls[0])}</text>'
    spans = "".join(f'<tspan x="{x}" dy="{0 if i == 0 else lh}">{esc(l)}</tspan>' for i, l in enumerate(ls))
    return f'<text x="{x}" y="{y}" class="{cls}"{a}>{spans}</text>'

def rect(x, y, w, h, cls="dg-box", rx=10):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/>'

def box(x, y, w, h, title, sub=None, cls="dg-box", center=False, tcls="dg-t", scls="dg-s", pad=14, rx=10):
    """A rectangle with a bold title and optional muted sub-lines."""
    out = [rect(x, y, w, h, cls, rx)]
    subs = _lines(sub) if sub else []
    block = 17 + 16 * len(subs)                    # title line + sub lines
    ty = y + (h - block) / 2 + 13
    if center:
        cx = x + w / 2
        out.append(txt(cx, ty, title, tcls, "middle"))
        if subs: out.append(txt(cx, ty + 18, subs, scls, "middle"))
    else:
        out.append(txt(x + pad, ty, title, tcls))
        if subs: out.append(txt(x + pad, ty + 18, subs, scls))
    return "".join(out)

def line(d, uid, cls="", end=True, start=False):
    acc = "acc" in cls.split()
    mk = f"{uid}-{'b' if acc else 'a'}"
    m = (f' marker-end="url(#{mk})"' if end else "") + (f' marker-start="url(#{mk})"' if start else "")
    return f'<path d="{d}" class="dg-line {cls}"{m}/>'

def badge(x, y, n, r=11):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" class="dg-num"/>'
            f'<text x="{x}" y="{y + 4.2}" class="dg-numt" text-anchor="middle">{n}</text>')

def svg(uid, w, h, title, desc, body, cls):
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{uid}-t {uid}-d" preserveAspectRatio="xMidYMin meet">'
            f'<title id="{uid}-t">{esc(title)}</title><desc id="{uid}-d">{esc(desc)}</desc>'
            f'<defs>'
            f'<marker id="{uid}-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" class="dg-mk"/></marker>'
            f'<marker id="{uid}-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" class="dg-mk acc"/></marker>'
            f'</defs>{body}</svg>')

def figure(wide, narrow, cap, legend=""):
    return f'''      <figure class="dg">
        <div class="dg-wrap">
          {wide}
          {narrow}
        </div>
        {legend}
        <figcaption>{cap}</figcaption>
      </figure>'''

def legend(items):
    """items: (kind, label) with kind in host|eng|shared|ext|line|dash."""
    sw = {
        "host": '<svg viewBox="0 0 22 14" aria-hidden="true"><rect x="1" y="1" width="20" height="12" rx="3" class="dg-host"/></svg>',
        "eng": '<svg viewBox="0 0 22 14" aria-hidden="true"><rect x="1" y="1" width="20" height="12" rx="3" class="dg-eng"/></svg>',
        "shared": '<svg viewBox="0 0 22 14" aria-hidden="true"><rect x="1" y="1" width="20" height="12" rx="3" class="dg-shared"/></svg>',
        "ext": '<svg viewBox="0 0 22 14" aria-hidden="true"><rect x="1" y="1" width="20" height="12" rx="3" class="dg-ext"/></svg>',
        "line": '<svg viewBox="0 0 26 14" aria-hidden="true"><path d="M1 7h20" class="dg-line"/><path d="M19 3l6 4-6 4z" class="dg-mk"/></svg>',
        "dash": '<svg viewBox="0 0 26 14" aria-hidden="true"><path d="M1 7h20" class="dg-line acc dash"/><path d="M19 3l6 4-6 4z" class="dg-mk acc"/></svg>',
    }
    lis = "".join(f'<li>{sw[k]}<span>{l}</span></li>' for k, l in items)
    return f'<ul class="dg-legend">{lis}</ul>'


# ---------------------------------------------------------------- 1. big picture
def big_picture(L):
    title = L("Light Browser architecture on Windows", "Light Browser-ის არქიტექტურა Windows-ზე", "Архитектура Light Browser в Windows")
    desc = L("The Light Browser host process (native C++ window, tab strip, toolbar, lb:// pages and built-in services) "
             "drives one WebView2 controller per tab. The tabs run in the Microsoft Edge WebView2 Runtime, a Chromium engine "
             "installed once with Windows: one browser process, a GPU process, the network service, utility processes and one "
             "renderer per site. The sync client talks to the sync server, the updater to GitHub Releases, the network service "
             "to websites, and with Hide my IP on, traffic goes through a local SOCKS5 relay to Tor or a proxy.",
             "Light Browser-ის მთავარი პროცესი (C++ ფანჯარა, ტაბების ზოლი, ხელსაწყოთა ზოლი, lb:// გვერდები და ჩაშენებული "
             "სერვისები) თითო ტაბზე ერთ WebView2 კონტროლერს მართავს. ტაბები მუშაობს Microsoft Edge WebView2 Runtime-ში, "
             "Chromium-ის ძრავში, რომელიც Windows-ში ერთხელ დგება: ერთი ბრაუზერის პროცესი, GPU პროცესი, ქსელის სერვისი, "
             "დამხმარე პროცესები და თითო საიტზე ერთი renderer. სინქრონიზაცია სერვერს უკავშირდება, განახლებები GitHub "
             "Releases-ს, ქსელის სერვისი საიტებს, ხოლო IP-ის დამალვისას ტრაფიკი ლოკალური SOCKS5 რელეთი Tor-ზე ან პროქსიზე გადის.",
             "Процесс Light Browser (нативное окно на C++, панель вкладок, панель инструментов, страницы lb:// и встроенные службы) "
             "управляет одним контроллером WebView2 на каждую вкладку. Вкладки работают в Microsoft Edge WebView2 Runtime, движке "
             "Chromium, который ставится в Windows один раз: один процесс браузера, процесс GPU, сетевая служба, служебные процессы "
             "и по одному рендереру на сайт. Клиент синхронизации связывается с сервером синхронизации, модуль обновлений с GitHub "
             "Releases, сетевая служба с сайтами, а при включённом «Скрыть IP» трафик идёт через локальный SOCKS5-ретранслятор в Tor или прокси.")

    # --- wide (1120 x 700)
    u = "bpw"
    b = []
    b.append(rect(10, 30, 860, 640, "dg-frame", 16))
    b.append(txt(26, 22, L("Your PC · Windows 10 / 11", "თქვენი კომპიუტერი · Windows 10 / 11", "Ваш ПК · Windows 10 / 11"), "dg-l"))
    b.append(rect(892, 30, 218, 640, "dg-frame", 16))
    b.append(txt(906, 22, L("Internet", "ინტერნეტი", "Интернет"), "dg-l"))

    # host process
    b.append(rect(28, 48, 824, 318, "dg-host", 14))
    b.append(txt(46, 76, L("Light Browser host process", "Light Browser-ის მთავარი პროცესი", "Процесс Light Browser"), "dg-h"))
    b.append(txt(46, 96, L("LightBrowser.exe · native C++ / Win32 · ≈6 MB", "LightBrowser.exe · C++ / Win32 · ≈6 MB", "LightBrowser.exe · нативный C++ / Win32 · ≈6 МБ"), "dg-s"))
    b.append(box(44, 112, 392, 52, L("Window, tab strip, toolbar", "ფანჯარა, ტაბების ზოლი, ხელსაწყოები", "Окно, вкладки, панель инструментов"),
                 L("drawn by the app itself (Win32 + GDI)", "ხატავს თავად აპლიკაცია (Win32 + GDI)", "рисует само приложение (Win32 + GDI)")))
    b.append(box(44, 172, 392, 52, L("lb:// pages", "lb:// გვერდები", "Страницы lb://"),
                 L("settings, privacy, AI: HTML built into the .exe", "პარამეტრები, დაცვა, AI: HTML თავად .exe-შია", "настройки, приватность, ИИ: HTML внутри .exe")))
    b.append(txt(46, 250, L("WebView2 controller · one per tab", "WebView2 კონტროლერი · თითო ტაბზე", "Контроллер WebView2 · один на вкладку"), "dg-l"))
    chips = [L("Tab 1", "ტაბი 1", "Вкладка 1"), L("Tab 2", "ტაბი 2", "Вкладка 2"), L("Tab 3", "ტაბი 3", "Вкладка 3"), L("Agent tab", "აგენტი", "Агент")]
    for i, c in enumerate(chips):
        b.append(box(44 + i * 99, 260, 93, 34, c, cls="dg-chip" + (" ai" if i == 3 else ""), center=True, tcls="dg-c"))
    b.append(txt(46, 324, L("Each tab is a WebView2 control drawn", "თითოეული ტაბი WebView2-ის კონტროლია", "Каждая вкладка является элементом WebView2"), "dg-s"))
    b.append(txt(46, 341, L("inside this window, with no window of its own.", "იმავე ფანჯარაში, საკუთარი ფანჯრის გარეშე.", "внутри этого окна, без своего окна."), "dg-s"))

    b.append(txt(458, 106, L("Built-in services", "ჩაშენებული სერვისები", "Встроенные службы"), "dg-l"))
    svc_l = [(L("Ad & tracker blocker", "რეკლამის ბლოკერი", "Блокировщик рекламы"), L("own rules + adblock-rust", "წესები + adblock-rust", "правила + adblock-rust")),
             (L("Privacy engine", "კონფიდენციალურობა", "Приватность"), L("7 levels · profile per tab", "7 დონე · პროფილი ტაბზე", "7 уровней · профили")),
             (L("Resource monitor", "რესურსების მონიტორი", "Монитор ресурсов"), L("tab sleeping · RAM limit", "ძილი · RAM ლიმიტი", "сон вкладок · лимит RAM")),
             (L("AI sessions", "AI სესიები", "ИИ-сессии"), "127.0.0.1:47801, :47802 …")]
    svc_r = [(L("Sync client", "სინქრონიზაცია", "Синхронизация"), L("encrypts on this PC", "შიფრავს ადგილზე", "шифрует на этом ПК")),
             (L("Updater", "განახლებები", "Обновления"), L("checks hourly · SHA-256", "ყოველ საათში · SHA-256", "раз в час · SHA-256")),
             (L("Tor client", "Tor კლიენტი", "Клиент Tor"), L("tor.exe, fetched on first use", "tor.exe, პირველ ჩართვაზე", "tor.exe, по запросу")),
             (L("SOCKS5 relay", "SOCKS5 რელე", "SOCKS5-ретранслятор"), L("127.0.0.1 · Hide my IP", "127.0.0.1 · IP-ის დამალვა", "127.0.0.1 · «Скрыть IP»"))]
    ys = [116, 176, 236, 306]
    for (t, s), y in zip(svc_l, ys):
        b.append(box(456, y, 190, 50, t, s, pad=12))
    for (t, s), y in zip(svc_r, ys):
        b.append(box(654, y, 190, 50, t, s, pad=12))
    b.append(line("M749 306 V292", u))                       # relay -> tor.exe

    # IPC between host and runtime
    b.append(line("M190 370 V420", u, start=True))
    b.append(txt(204, 393, L("COM / IPC: navigation, every request,", "COM / IPC: ნავიგაცია, ყოველი მოთხოვნა,", "COM / IPC: навигация, каждый запрос,"), "dg-s"))
    b.append(txt(204, 409, L("scripts, input, screenshots", "სკრიპტები, შეყვანა, სკრინშოტები", "скрипты, ввод, скриншоты"), "dg-s"))

    # runtime, shared with Windows
    b.append(rect(20, 380, 840, 282, "dg-shared", 14))
    b.append(rect(28, 426, 824, 178, "dg-eng", 14))
    b.append(txt(46, 452, "Microsoft Edge WebView2 Runtime · Chromium", "dg-h"))
    b.append(txt(560, 452, L("separate processes, sandboxed", "ცალკე პროცესები, sandbox-ში", "отдельные процессы в песочнице"), "dg-s"))
    b.append(box(44, 466, 248, 56, L("Browser process", "ბრაუზერის პროცესი", "Процесс браузера"), L("one for all tabs · profiles", "ერთი ყველა ტაბზე · პროფილები", "один на все вкладки · профили"), "dg-in", pad=12))
    b.append(box(300, 466, 118, 56, L("GPU process", "GPU პროცესი", "GPU-процесс"), L("draws pages", "ხატვა", "рисует"), "dg-in", pad=12))
    b.append(box(426, 466, 152, 56, L("Utility processes", "დამხმარე", "Служебные"), L("audio, storage …", "აუდიო, საცავი …", "звук, хранилище …"), "dg-in", pad=12))
    b.append(box(586, 466, 258, 56, L("Network service", "ქსელის სერვისი", "Сетевая служба"), L("DNS over HTTPS · HTTP cache · TLS", "DNS over HTTPS · ქეში · TLS", "DNS over HTTPS · HTTP-кэш · TLS"), "dg-in", pad=12))
    b.append(txt(46, 546, L("Renderer processes · one per site", "Renderer პროცესები · თითო საიტზე", "Процессы рендеринга · по одному на сайт"), "dg-l"))
    rpre = L("renderer · ", "renderer · ", "рендерер · ")
    rends = ["github.com", "youtube.com", "wikipedia.org", L("agent's page", "აგენტის გვერდი", "страница агента")]
    for i, r in enumerate(rends):
        b.append(box(44 + i * 201, 556, 193, 34, rpre + r, cls="dg-in", center=True, tcls="dg-c"))
    b.append(txt(36, 628, L("Shared with Windows: installed once, updated by Microsoft, the same engine files as Edge and used by Teams,",
                            "საერთოა Windows-თან: დგება ერთხელ, ანახლებს Microsoft, იგივე ფაილებია, რაც Edge-ში, და მას Teams-იც",
                            "Общий с Windows: ставится один раз, обновляется Microsoft, это те же файлы движка, что у Edge."), "dg-s"))
    b.append(txt(36, 646, L("Outlook and other apps. Light Browser does not ship it, so its installer is ≈8 MB instead of ≈100+ MB.",
                            "და Outlook-იც იყენებს. Light Browser მას არ შეიცავს, ამიტომ ინსტალერი ≈8 MB-ია და არა 100+ MB.",
                            "Им пользуются Teams и Outlook. Light Browser его не включает, поэтому установщик ≈8 МБ, а не 100+ МБ."), "dg-s"))

    # internet
    ext = [(116, L("Sync server", "სინქრ. სერვერი", "Сервер синхронизации"), L("stores ciphertext only", "ინახავს მხოლოდ შიფრს", "хранит только шифр")),
           (176, "GitHub Releases", L("installer + .sha256", "ინსტალერი + .sha256", "установщик + .sha256")),
           (236, L("Tor network", "Tor ქსელი", "Сеть Tor"), L("3 relays per circuit", "3 კვანძი წრედში", "3 узла в цепочке")),
           (306, L("Proxies", "პროქსი", "Прокси"), L("free pool or your own", "უფასო სია ან თქვენი", "бесплатные или свой")),
           (466, L("Websites", "ვებსაიტები", "Сайты"), "HTTPS")]
    for y, t, s in ext:
        b.append(box(904, y, 194, 50 if y != 466 else 56, t, s, "dg-ext", pad=12))
    b.append(line("M844 141 H902", u))
    b.append(line("M844 201 H902", u))
    b.append(line("M844 261 H902", u, "acc dash"))
    b.append(line("M844 331 H902", u, "acc dash"))
    b.append(line("M844 494 H902", u))
    b.append(line("M780 466 V358", u, "acc dash"))
    b.append(txt(788, 418, "socks5", "dg-s acc-t"))
    wide = svg(u, 1120, 680, title, desc, "".join(b), "wide")

    # --- narrow (360 x 1290)
    u = "bpn"
    n = []
    n.append(txt(8, 16, L("Your PC · Windows 10 / 11", "თქვენი კომპიუტერი · Windows", "Ваш ПК · Windows 10 / 11"), "dg-l"))
    n.append(rect(4, 26, 352, 470, "dg-host", 14))
    n.append(txt(18, 52, L("Light Browser host process", "Light Browser-ის პროცესი", "Процесс Light Browser"), "dg-h"))
    n.append(txt(18, 70, L("native C++ / Win32 · ≈6 MB", "C++ / Win32 · ≈6 MB", "нативный C++ / Win32 · ≈6 МБ"), "dg-s"))
    n.append(box(16, 84, 328, 50, L("Window, tab strip, toolbar", "ფანჯარა, ტაბები, ხელსაწყოები", "Окно, вкладки, панели"), L("drawn by the app (Win32 + GDI)", "ხატავს თავად აპლიკაცია", "рисует само приложение (Win32 + GDI)"), pad=12))
    n.append(box(16, 140, 328, 50, L("lb:// pages", "lb:// გვერდები", "Страницы lb://"), L("HTML built into the .exe", "HTML თავად .exe-შია", "HTML внутри .exe"), pad=12))
    n.append(txt(18, 212, L("WebView2 controller · one per tab", "WebView2 კონტროლერი · თითო ტაბზე", "WebView2 · один на вкладку"), "dg-l"))
    for i, c in enumerate(chips):
        n.append(box(16 + i * 83, 220, 77, 30, c if i < 3 else L("Agent", "აგენტი", "Агент"), cls="dg-chip" + (" ai" if i == 3 else ""), center=True, tcls="dg-c"))
    n.append(txt(18, 274, L("Built-in services", "ჩაშენებული სერვისები", "Встроенные службы"), "dg-l"))
    allsvc = [svc_l[0], svc_r[0], svc_l[1], svc_r[1], svc_l[2], svc_r[2], svc_l[3], svc_r[3]]
    short = {svc_l[0][0]: L("Ad blocker", "ბლოკერი", "Блокировщик"), svc_l[1][0]: L("Privacy engine", "დაცვის დონეები", "Приватность"),
             svc_l[2][0]: L("Resource monitor", "რესურსები", "Ресурсы"), svc_r[3][0]: L("SOCKS5 relay", "SOCKS5 რელე", "SOCKS5-ретранслятор")}
    for i, (t, s) in enumerate(allsvc):
        x = 16 + (i % 2) * 168; y = 284 + (i // 2) * 46
        n.append(box(x, y, 160, 40, short.get(t, t), cls="dg-box", tcls="dg-t sm", pad=10,
                     sub=None))
    n.append(txt(18, 484, L("sync, updater, Tor, relay → Internet (below)", "სინქრ., განახლება, Tor, რელე → ინტერნეტი", "синхронизация, обновления, Tor → Интернет"), "dg-s"))
    n.append(line("M180 500 V540", u, start=True))
    n.append(txt(192, 524, "COM / IPC", "dg-s"))
    n.append(rect(4, 548, 352, 474, "dg-shared", 14))
    n.append(rect(12, 558, 336, 386, "dg-eng", 12))
    n.append(txt(24, 584, "WebView2 Runtime · Chromium", "dg-h"))
    n.append(txt(24, 602, L("separate processes, sandboxed", "ცალკე პროცესები, sandbox-ში", "отдельные процессы в песочнице"), "dg-s"))
    n.append(box(24, 614, 312, 50, L("Browser process", "ბრაუზერის პროცესი", "Процесс браузера"), L("one for all tabs · profiles", "ერთი ყველა ტაბზე · პროფილები", "один на все вкладки · профили"), "dg-in", pad=12))
    n.append(box(24, 670, 153, 50, L("GPU process", "GPU პროცესი", "GPU-процесс"), L("draws pages", "ხატავს გვერდებს", "рисует страницы"), "dg-in", pad=10))
    n.append(box(183, 670, 153, 50, L("Utility", "დამხმარე", "Служебные"), L("audio, storage …", "აუდიო, საცავი …", "звук, хранилище …"), "dg-in", pad=10))
    n.append(box(24, 726, 312, 50, L("Network service", "ქსელის სერვისი", "Сетевая служба"), L("DNS over HTTPS · HTTP cache · TLS", "DNS over HTTPS · ქეში · TLS", "DNS over HTTPS · HTTP-кэш · TLS"), "dg-in", pad=12))
    n.append(txt(26, 800, L("Renderers · one per site", "Renderer-ები · თითო საიტზე", "Рендереры · по одному на сайт"), "dg-l"))
    for i, r in enumerate(rends):
        n.append(box(24, 808 + i * 32, 312, 27, rpre + r, cls="dg-in", center=True, tcls="dg-c"))
    n.append(txt(16, 966, L("Shared with Windows: installed once,", "საერთოა Windows-თან: დგება ერთხელ,", "Общий с Windows: ставится один раз,"), "dg-s"))
    n.append(txt(16, 983, L("updated by Microsoft, same files as Edge.", "ანახლებს Microsoft, ფაილები Edge-ისაა.", "обновляется Microsoft, файлы как у Edge."), "dg-s"))
    n.append(txt(16, 1000, L("Not in our installer, so it is ≈8 MB.", "ინსტალერში არ არის, ამიტომ ≈8 MB-ია.", "В установщике его нет, поэтому ≈8 МБ."), "dg-s"))
    n.append(txt(8, 1050, L("Internet", "ინტერნეტი", "Интернет"), "dg-l"))
    rows = [(L("Sync client", "სინქრონიზაცია", "Синхронизация"), L("Sync server (ciphertext)", "სერვერი (შიფრი)", "Сервер (только шифр)"), False),
            (L("Updater", "განახლებები", "Обновления"), "GitHub + .sha256", False),
            (L("Network service", "ქსელის სერვისი", "Сеть WebView2"), L("Websites", "ვებსაიტები", "Сайты"), False),
            (L("Relay / tor.exe", "რელე / tor.exe", "SOCKS5 / tor.exe"), L("Tor or a proxy", "Tor ან პროქსი", "Tor или прокси"), True)]
    for i, (a, c, d) in enumerate(rows):
        y = 1060 + i * 54
        n.append(box(4, y, 128, 44, a, cls="dg-box", tcls="dg-t sm", pad=10))
        n.append(line(f"M134 {y + 22} H176", u, "acc dash" if d else ""))
        n.append(box(180, y, 176, 44, c, cls="dg-ext", tcls="dg-t sm", pad=10))
    narrow = svg(u, 360, 1280, title, desc, "".join(n), "narrow")

    leg = legend([("host", L("Light Browser (our code)", "Light Browser (ჩვენი კოდი)", "Light Browser (наш код)")),
                  ("eng", "WebView2 / Chromium (Microsoft)"),
                  ("shared", L("installed with Windows, shared", "Windows-თან ერთად, საერთო", "ставится с Windows, общий")),
                  ("ext", L("on the Internet", "ინტერნეტში", "в интернете")),
                  ("line", L("calls and data", "გამოძახება და მონაცემები", "вызовы и данные")),
                  ("dash", L("only with Hide my IP on", "მხოლოდ IP-ის დამალვისას", "только при включённом «Скрыть IP»"))])
    cap = L("One process is ours, the rest is the engine Windows already has. The 8 MB download is the shell and its services; "
            "Chromium itself is the WebView2 Runtime.",
            "ერთი პროცესი ჩვენია, დანარჩენი Windows-ში უკვე არსებული ძრავია. 8 მეგაბაიტი გარსი და მისი სერვისებია, თავად "
            "Chromium კი WebView2 Runtime-ია.",
            "Наш только один процесс, остальное делает движок, который уже есть в Windows. Загрузка в 8 МБ состоит из оболочки и её "
            "служб, а сам Chromium приходит в составе WebView2 Runtime.")
    return figure(wide, narrow, cap, leg)


# ---------------------------------------------------------------- 2. page load
def page_load(L):
    title = L("What happens when you open a page", "რა ხდება, როცა გვერდს ხსნით", "Что происходит, когда вы открываете страницу")
    desc = L("Eight steps across three columns: the Light Browser host, the WebView2 browser and network processes, and the "
             "page's renderer. The host checks the navigation, strips tracking parameters, then answers every request event "
             "with a list check of about one microsecond; the network service fetches what is allowed; the renderer runs the "
             "ad-hiding scripts and the page is painted.",
             "რვა ნაბიჯი სამ სვეტში: Light Browser-ის პროცესი, WebView2-ის ბრაუზერისა და ქსელის პროცესები და გვერდის renderer. "
             "პროცესი ამოწმებს ნავიგაციას, შლის თვალთვალის პარამეტრებს, შემდეგ ყოველ მოთხოვნას დაახლოებით ერთ მიკროწამში "
             "ამოწმებს სიებით; ქსელის სერვისი ტვირთავს ნებადართულს, renderer უშვებს რეკლამის დამალვის სკრიპტებს და გვერდი იხატება.",
             "Восемь шагов в трёх колонках: процесс Light Browser, процессы браузера и сети WebView2 и рендерер страницы. Процесс "
             "проверяет навигацию, убирает параметры слежки и отвечает на каждый запрос проверкой по спискам примерно за одну "
             "микросекунду; сетевая служба загружает разрешённое, рендерер запускает скрипты скрытия рекламы, и страница отрисовывается.")
    steps = [
        (0, L("Address bar", "მისამართის ზოლი", "Адресная строка"),
         [L("You type a URL or a search. Keywords such", "წერთ მისამართს ან საძიებო სიტყვას. yt, w,", "Вы вводите адрес или запрос."),
          L("as yt, w, gh expand here, in the host.", "gh და სხვა მოკლე სიტყვები აქვე იშლება.", "Сокращения yt, w, gh раскрываются тут.")]),
        (0, L("Navigation starting", "ნავიგაციის დაწყება", "Начало навигации"),
         [L("Agent tab: off its allowed sites → cancelled.", "აგენტის ტაბი: სიის გარეთ → უქმდება.", "Вкладка агента вне списка → отмена."),
          L("utm_*, fbclid, gclid … removed, restarted clean.", "utm_*, fbclid, gclid … იშლება, თავიდან იწყება.", "utm_*, fbclid … удаляются, и заново.")]),
        (1, L("Request leaves the engine", "მოთხოვნა ძრავიდან გადის", "Запрос покидает движок"),
         [L("The document, then every image, script,", "ჯერ დოკუმენტი, შემდეგ ყოველი სურათი,", "Документ, затем картинки, скрипты,"),
          L("font and XHR it needs. 66 on a heavy page.", "სკრიპტი, შრიფტი, XHR. მძიმე გვერდზე 66.", "шрифты, XHR. На тяжёлой странице 66.")]),
        (0, L("Request hook · ≈1 µs", "მოთხოვნის ფილტრი · ≈1 µs", "Фильтр запросов · ≈1 мкс"),
         [L("Host rules, URL index, adblock-rust → 403.", "ჰოსტები, URL ინდექსი, adblock-rust → 403.", "Хосты, индекс URL, adblock-rust → 403."),
          L("Trackers: no cookies, Referer cut to origin.", "ტრეკერს: cookie არა, Referer მხოლოდ origin.", "Трекерам: без cookie, Referer = origin.")]),
        (1, L("Network service", "ქსელის სერვისი", "Сетевая служба"),
         [L("DNS over HTTPS (1.1.1.1), 256 MB HTTP", "DNS over HTTPS (1.1.1.1), 256 MB-იანი", "DNS over HTTPS (1.1.1.1), кэш 256 МБ,"),
          L("cache, TLS to the site. Blocked never leave.", "ქეში, TLS. დაბლოკილი არსად მიდის.", "TLS к сайту. Блокированное не уходит.")]),
        (2, L("Document created", "დოკუმენტი შეიქმნა", "Документ создан"),
         [L("Before the page's own scripts: ad CSS and", "გვერდის სკრიპტებამდე: რეკლამის CSS და", "До скриптов сайта: CSS от рекламы"),
          L("the YouTube script that prunes ad slots.", "YouTube-ის სკრიპტი რეკლამის წასაშლელად.", "и скрипт, чистящий рекламу YouTube.")]),
        (2, "DOMContentLoaded",
         [L("The host sends EasyList element-hiding", "პროცესი აგზავნის EasyList-ის დამალვის", "Процесс шлёт правила скрытия"),
          L("rules for this site, each checked first.", "წესებს ამ საიტისთვის, თითო შემოწმებით.", "EasyList для сайта, каждое с проверкой.")]),
        (1, L("Painted", "გამოსახულია", "Отрисовано"),
         [L("Compositor and GPU process draw it into", "კომპოზიტორი და GPU პროცესი გვერდს", "Композитор и GPU-процесс выводят"),
          L("the tab's area of the Light Browser window.", "Light Browser-ის ფანჯრის ტაბში ხატავს.", "её во вкладку окна Light Browser.")]),
    ]
    cols = [L("Light Browser host", "Light Browser-ის პროცესი", "Процесс Light Browser"),
            L("WebView2 browser · network · GPU", "WebView2 ბრაუზერი · ქსელი · GPU", "WebView2: браузер · сеть · GPU"),
            L("Renderer (the page)", "Renderer (გვერდი)", "Рендерер (страница)")]
    cls = ["dg-host", "dg-eng", "dg-eng"]

    # --- wide (1120 x 742)
    u = "plw"
    b = []
    cx = [20, 384, 748]; cw = 352
    for i, c in enumerate(cols):
        b.append(rect(cx[i], 0, cw, 734, "dg-lane" + (" host" if i == 0 else ""), 14))
        b.append(txt(cx[i] + 18, 30, c, "dg-l"))
    y0, step = 50, 85
    bw, bh = 324, 72
    pos = []
    for k, (col, t, s) in enumerate(steps):
        x = cx[col] + 14; y = y0 + k * step
        pos.append((x, y))
        b.append(box(x, y, bw, bh, t, s, cls[col] if col == 0 else "dg-in", pad=40))
        b.append(badge(x + 20, y + 22, k + 1))
    for k in range(len(steps) - 1):
        (x1, y1), (x2, y2) = pos[k], pos[k + 1]
        c1, c2 = steps[k][0], steps[k + 1][0]
        k_cls = "acc" if k == 3 else ""
        if c1 == c2:
            b.append(line(f"M{x1 + 60} {y1 + bh} V{y2}", u, k_cls))
        elif c2 > c1:
            b.append(line(f"M{x1 + bw} {y1 + bh / 2} H{x2 + 60} V{y2}", u, k_cls))
        else:
            b.append(line(f"M{x1} {y1 + bh / 2} H{x2 + bw - 60} V{y2}", u, k_cls))
    # the request hook is a round trip: the engine waits for the host's answer
    b.append(txt(pos[3][0] + bw - 72, pos[3][1] - 14, L("request event, the engine waits", "მოთხოვნის მოვლენა, ძრავი ელოდება", "событие запроса, движок ждёт"), "dg-s", "end"))
    b.append(txt(pos[4][0] + 72, pos[3][1] + bh / 2 + 22, L("answer: allow, or a 403", "პასუხი: დაშვება ან 403", "ответ: разрешить или 403"), "dg-s acc-t"))
    wide = svg(u, 1120, 734, title, desc, "".join(b), "wide")

    # --- narrow (360 x ...)
    u = "pln"
    n = []
    y = 4
    tags = [L("host", "პროცესი", "процесс"), L("engine", "ძრავი", "движок"), L("renderer", "renderer", "рендерер")]
    for k, (col, t, s) in enumerate(steps):
        h = 96
        n.append(rect(4, y, 352, h, cls[col] if col == 0 else "dg-in", 12))
        n.append(badge(26, y + 24, k + 1))
        n.append(txt(46, y + 29, t, "dg-t"))
        n.append(f'<rect x="{352 - 8 - 74}" y="{y + 12}" width="74" height="22" rx="11" class="dg-tag{" host" if col == 0 else ""}"/>')
        n.append(txt(352 - 8 - 37, y + 27, tags[col], "dg-tagt", "middle"))
        n.append(txt(18, y + 56, s, "dg-s", lh=17))
        if k < len(steps) - 1:
            n.append(line(f"M180 {y + h} V{y + h + 20}", u, "acc" if k == 2 else ""))
        y += h + 20
    narrow = svg(u, 360, y - 16, title, desc, "".join(n), "narrow")
    cap = L("Steps 3 and 4 repeat for every sub-resource. The engine waits for the host's answer on each one, "
            "which is why the check has to be fast: a hash lookup on the host, a 4-byte index over the URL patterns, "
            "then Brave's adblock-rust for the full EasyList syntax.",
            "მე-3 და მე-4 ნაბიჯი ყოველ რესურსზე მეორდება. ძრავი თითოეულზე პროცესის პასუხს ელოდება, ამიტომ შემოწმება "
            "სწრაფი უნდა იყოს: ჰოსტის ძებნა ჰეშ-ცხრილში, 4-ბაიტიანი ინდექსი URL შაბლონებზე, შემდეგ კი Brave-ის adblock-rust "
            "EasyList-ის სრული სინტაქსისთვის.",
            "Шаги 3 и 4 повторяются для каждого подресурса. Движок ждёт ответа процесса по каждому из них, поэтому проверка "
            "должна быть быстрой: поиск хоста в хеш-таблице, 4-байтовый индекс по шаблонам URL, затем adblock-rust от Brave "
            "для полного синтаксиса EasyList.")
    return figure(wide, narrow, cap)


def tab_life(L):
    title = L("What happens to a tab you leave", "რა ემართება ტაბს, რომელსაც ტოვებთ", "Что происходит с вкладкой, которую вы покинули")
    desc = L("Timeline: at 0 seconds the tab's memory target drops to low; after 3 seconds it is frozen unless media plays; "
             "after 10 minutes it is unloaded and its renderer exits; if the window stays minimized for 3 minutes the whole "
             "engine stops and only the shell remains.",
             "დროის ხაზი: 0 წამზე ტაბის მეხსიერების სამიზნე მცირდება; 3 წამში ის იყინება, თუ მედია არ უკრავს; 10 წუთში ტაბი "
             "იტვირთება მეხსიერებიდან და მისი renderer იხურება; თუ ფანჯარა 3 წუთი ჩაკეცილია, მთელი ძრავი ჩერდება და მხოლოდ გარსი რჩება.",
             "Шкала времени: через 0 секунд вкладке снижается лимит памяти; через 3 секунды она замораживается, если не играет медиа; "
             "через 10 минут выгружается, и её рендерер завершается; если окно свёрнуто 3 минуты, останавливается весь движок "
             "и остаётся только оболочка.")
    pts = [(L("0 s", "0 წმ", "0 с"), L("Hidden", "დამალულია", "Скрыта"),
            [L("memory target: low", "მეხსიერება: დაბალი", "лимит памяти: низкий"), L("(Chromium trims caches)", "(Chromium ქეშს წმენდს)", "(Chromium чистит кэши)")]),
           (L("3 s", "3 წმ", "3 с"), L("Frozen", "გაყინულია", "Заморожена"),
            [L("no timers, no script,", "ტაიმერები და სკრიპტი", "таймеры и скрипты стоят,"), L("≈0 % CPU", "ჩერდება, CPU ≈0 %", "CPU ≈0 %")]),
           (L("10 min", "10 წთ", "10 мин"), L("Unloaded", "გამოტვირთულია", "Выгружена"),
            [L("renderer exits, RAM freed,", "renderer იხურება, RAM", "рендерер закрыт, RAM свободна,"), L("❄ reloads on click", "თავისუფლდება, ❄ დაწკაპებით", "❄ загрузится по клику")])]
    deep = (L("Window minimized · 3 min", "ფანჯარა ჩაკეცილია · 3 წთ", "Окно свёрнуто · 3 мин"), L("Deep sleep", "ღრმა ძილი", "Глубокий сон"),
            [L("every Chromium process exits;", "Chromium-ის ყველა პროცესი", "все процессы Chromium закрыты,"), L("the ≈35 MB shell remains", "იხურება, რჩება ≈35 MB-იანი გარსი", "остаётся оболочка на ≈35 МБ")])
    guard = L("Never for a tab that plays audio or video, has unsaved form input, is pinned (no unload) or is used by an agent.",
              "არასოდეს ეხება ტაბს, რომელიც აუდიოს ან ვიდეოს უკრავს, რომელშიც შეუნახავი ტექსტია, დამაგრებულს (გამოტვირთვა) ან აგენტის ტაბს.",
              "Это не касается вкладок, где играет звук или видео, есть несохранённый ввод в форме, закреплённых (их не выгружают) "
              "и вкладок, с которыми работает агент.")
    # --- wide
    u = "tlw"
    b = []
    b.append(line("M40 60 H780", u))
    b.append(line("M860 60 H1080", u, "dash"))
    xs = [60, 300, 540, 880]
    for i, (when, t, s) in enumerate(pts + [deep]):
        x = xs[i]
        b.append(f'<circle cx="{x}" cy="60" r="7" class="dg-dot{" acc" if i == 3 else ""}"/>')
        b.append(txt(x, 36, when, "dg-l"))
        b.append(txt(x, 96, t, "dg-t"))
        b.append(txt(x, 118, s, "dg-s"))
    wide = svg(u, 1120, 140, title, desc, "".join(b), "wide")
    # --- narrow
    u = "tln"
    n = []
    n.append(line("M24 14 V392", u))
    for i, (when, t, s) in enumerate(pts + [deep]):
        y = 20 + i * 98
        n.append(f'<circle cx="24" cy="{y}" r="7" class="dg-dot{" acc" if i == 3 else ""}"/>')
        n.append(txt(46, y + 5, when, "dg-l"))
        n.append(txt(46, y + 28, t, "dg-t"))
        n.append(txt(46, y + 48, s, "dg-s", lh=17))
    narrow = svg(u, 360, 410, title, desc, "".join(n), "narrow")
    cap = guard + " " + L("The active tab is also frozen after 10 minutes with the window in the background.",
                         "აქტიური ტაბიც იყინება, თუ ფანჯარა 10 წუთი ფონზეა.",
                         "Активная вкладка тоже замораживается, если окно 10 минут находится в фоне.")
    return f'''      <figure class="dg dg-tl">
        <div class="dg-wrap">
          {wide}
          {narrow}
        </div>
        <figcaption>{cap}</figcaption>
      </figure>'''


# ---------------------------------------------------------------- 3. AI agent
def agent(L):
    title = L("How an AI agent drives a tab", "როგორ მართავს AI აგენტი ტაბს", "Как ИИ-агент управляет вкладкой")
    desc = L("An agent such as Claude Code calls the lbai CLI or its MCP server over stdio. lbai sends the command over HTTP or "
             "WebSocket to session N's own port on 127.0.0.1 with that session's key. The host checks the session's limits, "
             "may ask you to approve a risky action, puts the command in the tab's queue and runs it in a background tab that "
             "keeps rendering off-screen. The result, text, data or a screenshot, goes back the same way. Your tabs and other "
             "sessions' tabs are out of reach.",
             "აგენტი, მაგალითად Claude Code, იძახებს lbai CLI-ს ან მის MCP სერვერს stdio-თი. lbai ბრძანებას HTTP-ით ან "
             "WebSocket-ით აგზავნის N სესიის საკუთარ პორტზე 127.0.0.1-ზე, ამ სესიის გასაღებით. პროცესი ამოწმებს სესიის "
             "შეზღუდვებს, სარისკო მოქმედებაზე შეიძლება თქვენი თანხმობა მოითხოვოს, ბრძანებას ტაბის რიგში აყენებს და უშვებს "
             "ფონურ ტაბში, რომელიც ეკრანს მიღმა იხატება. შედეგი (ტექსტი, მონაცემები ან სკრინშოტი) იმავე გზით ბრუნდება. "
             "თქვენს ტაბებს და სხვა სესიების ტაბებს აგენტი ვერ წვდება.",
             "Агент, например Claude Code, вызывает lbai CLI или его MCP-сервер через stdio. lbai отправляет команду по HTTP или "
             "WebSocket на собственный порт сессии N на 127.0.0.1 с ключом этой сессии. Процесс проверяет лимиты сессии, для "
             "рискованного действия может спросить ваше согласие, ставит команду в очередь вкладки и выполняет её в фоновой "
             "вкладке, которая продолжает рендериться за пределами экрана. Результат (текст, данные или скриншот) возвращается "
             "тем же путём. Ваши вкладки и вкладки других сессий агенту недоступны.")
    s1 = (L("Agent", "აგენტი", "Агент"), ["Claude Code, Claude Desktop,", L("any MCP client or script", "MCP კლიენტი ან სკრიპტი", "любой MCP-клиент или скрипт")])
    s2 = ("lbai.mjs", ["CLI: lbai -s 2 open …", "MCP: lbai mcp -s 2 (stdio)"])
    s3 = (L("Session 2 · 127.0.0.1:47802", "სესია 2 · 127.0.0.1:47802", "Сессия 2 · 127.0.0.1:47802"),
          [L("own key · loopback only ·", "საკუთარი გასაღები, მხოლოდ", "свой ключ · только loopback ·"), L("web pages refused (Origin)", "loopback; ვებგვერდებს უარი", "веб-страницам отказ (Origin)")])
    s4 = (L("Limits & approval", "შეზღუდვები და თანხმობა", "Лимиты и согласие"),
          [L("allowed sites · read-only ·", "ნებადართული საიტები, მხოლოდ", "разрешённые сайты · чтение ·"), L("pay/delete/send → you decide", "კითხვა; გადახდა/წაშლა → თქვენ", "оплата/удаление → решаете вы")])
    s5 = (L("Per-tab queue", "ტაბის რიგი", "Очередь вкладки"),
          [L("one tab: commands in order", "ერთ ტაბში ბრძანებები რიგით,", "в одной вкладке по очереди,"), L("other tabs: in parallel", "სხვა ტაბებში პარალელურად", "в разных вкладках параллельно")])
    s6 = (L("Owned background tab", "სესიის ფონური ტაბი", "Фоновая вкладка сессии"),
          [L("parked off-screen, still", "ეკრანს მიღმაა, მაგრამ იხატება;", "за пределами экрана, но"), L("rendering, never sleeps", "არ იძინებს, სანამ საჭიროა", "рендерится и не засыпает")])
    ret = L("result: text · JSON / CSV · screenshot (JPEG)", "შედეგი: ტექსტი · JSON / CSV · სკრინშოტი (JPEG)", "результат: текст · JSON / CSV · скриншот (JPEG)")
    wire_l = [L("→ HTTP POST /cmd or WebSocket /ws,", "→ HTTP POST /cmd ან WebSocket /ws,", "→ HTTP POST /cmd или WebSocket /ws,"),
              L("with the session's key", "სესიის გასაღებით", "с ключом сессии")]

    # --- wide (1120 x 600)
    u = "agw"
    b = []
    b.append(rect(10, 10, 300, 270, "dg-frame", 14))
    b.append(txt(26, 36, L("Outside the browser", "ბრაუზერის გარეთ", "Вне браузера"), "dg-l"))
    b.append(rect(330, 10, 780, 608, "dg-frame", 14))
    b.append(txt(346, 36, L("Inside Light Browser", "Light Browser-ის შიგნით", "Внутри Light Browser"), "dg-l"))
    W, H = 260, 74
    P = {1: (30, 52), 2: (30, 136), 3: (350, 52), 4: (640, 52), 5: (640, 166), 6: (350, 166)}
    for i, (t, s) in enumerate([s1, s2, s3, s4, s5, s6], 1):
        x, y = P[i]
        b.append(box(x, y, W if i < 3 else 270, H, t, s, "dg-box" if i < 3 else ("dg-host" if i < 6 else "dg-chip ai"), pad=42))
        b.append(badge(x + 21, y + 24, i))
    b.append(line("M160 126 V136", u))
    b.append(line("M290 173 H316 V89 H350", u))
    b.append(txt(30, 238, wire_l, "dg-s", lh=16))
    b.append(line("M620 89 H640", u))
    b.append(line("M775 126 V166", u))
    b.append(line("M640 203 H620", u))
    # result back
    b.append(line("M485 240 V306 H270 V210", u, "acc"))
    b.append(txt(496, 324, ret, "dg-s acc-t"))
    # approval bar
    b.append(rect(640, 252, 450, 40, "dg-ask", 10))
    b.append(txt(656, 277, L("Pay now? The agent wants to click “Buy”.  Allow · Deny", "გადავიხადო? აგენტს „ყიდვა“ უნდა.  დაშვება · უარი",
                             "Оплатить? Агент жмёт «Купить».  Разрешить · Отказать"), "dg-s ask-t"))
    b.append(line("M905 126 H1000 V252", u, "dash"))
    b.append(txt(1008, 200, L("bar under the", "ზოლი ზემოთ,", "панель вверху,"), "dg-s"))
    b.append(txt(1008, 216, L("toolbar · 120 s", "120 წამი", "120 с"), "dg-s"))
    b.append(txt(1008, 232, L("→ deny", "→ უარი", "→ отказ"), "dg-s"))
    # isolation
    b.append(txt(346, 344, L("Who can reach which tab", "ვინ რომელ ტაბს წვდება", "Кому доступна какая вкладка"), "dg-l"))
    its = L("its tab", "მისი ტაბი", "её вкладка")
    lanes = [(L("Session 1", "სესია 1", "Сессия 1"), ":47801 · " + L("key A", "გასაღები A", "ключ A"), [its, its], "ai"),
             (L("Session 2", "სესია 2", "Сессия 2"), ":47802 · " + L("key B", "გასაღები B", "ключ B"), [its], "ai2"),
             (L("Your tabs", "თქვენი ტაბები", "Ваши вкладки"), L("no port, no key", "პორტი და გასაღები არ აქვს", "нет порта и ключа"),
              ["github.com", L("bank", "ბანკი", "банк"), L("Private tab", "პირადი ტაბი", "Приватная вкладка")], "")]
    lx = [350, 600, 850]
    for i, (t, s, tabs, k) in enumerate(lanes):
        x = lx[i]
        b.append(rect(x, 356, 240, 246, "dg-lane" + (" host" if i < 2 else ""), 12))
        b.append(txt(x + 16, 384, t, "dg-t"))
        b.append(txt(x + 16, 403, s, "dg-s"))
        for j, tb in enumerate(tabs):
            b.append(box(x + 16, 418 + j * 44, 208, 34, tb, cls="dg-chip" + (" " + k if k else ""), center=True, tcls="dg-c"))
    own = L("sees only its own tabs", "ხედავს მხოლოდ თავისას", "видит только свои вкладки")
    b.append(txt(366, 588, own, "dg-s"))
    b.append(txt(616, 588, own, "dg-s"))
    b.append(txt(866, 556, [L("closed to agents unless you", "აგენტისთვის დახურულია, თუ", "закрыты для агентов, пока"),
                            L("switch on “Can use my tabs”;", "არ ჩართავთ „ჩემს ტაბებს“;", "не включены «Мои вкладки»;"),
                            L("Private tabs: never", "პირადი ტაბი: არასდროს", "приватные: никогда")], "dg-s"))
    for x in (595, 845):
        b.append(f'<path d="M{x} 362 V596" class="dg-wall"/>')
    wide = svg(u, 1120, 626, title, desc, "".join(b), "wide")

    # --- narrow
    u = "agn"
    n = []
    y = 4
    seq = [s1, s2, s3, s4, s5, s6]
    for i, (t, s) in enumerate(seq, 1):
        cls = "dg-box" if i < 3 else ("dg-host" if i < 6 else "dg-chip ai")
        n.append(box(4, y, 352, 78, t, s, cls, pad=44))
        n.append(badge(25, y + 26, i))
        if i == 2:
            n.append(line(f"M180 {y + 78} V{y + 112}", u))
            n.append(txt(190, y + 100, L("HTTP / WebSocket + key", "HTTP / WS + გასაღები", "HTTP / WebSocket + ключ"), "dg-s"))
            y += 112
        elif i < 6:
            n.append(line(f"M180 {y + 78} V{y + 98}", u))
            y += 98
        else:
            y += 78
    n.append(line(f"M180 {y} V{y + 26}", u, "acc"))
    n.append(rect(4, y + 30, 352, 44, "dg-in", 10))
    n.append(txt(180, y + 57, L("back to the agent: text · JSON · JPEG", "აგენტს უბრუნდება: ტექსტი · JSON · JPEG", "обратно агенту: текст · JSON · JPEG"), "dg-s acc-t", "middle"))
    y += 92
    n.append(rect(4, y, 352, 56, "dg-ask", 10))
    n.append(txt(18, y + 24, L("Risky click? A bar asks you: Allow · Deny", "სარისკო დაწკაპება? ზოლი გეკითხებათ", "Рискованный клик? Панель спросит вас."), "dg-s ask-t"))
    n.append(txt(18, y + 42, L("No answer in 120 s → denied.", "დაშვება · უარი; 120 წამში პასუხის გარეშე → უარი.", "Нет ответа за 120 с → отказ."), "dg-s"))
    y += 74
    n.append(txt(6, y + 10, L("Who can reach which tab", "ვინ რომელ ტაბს წვდება", "Кому доступна какая вкладка"), "dg-l"))
    y += 20
    for i, (t, s, tabs, k) in enumerate(lanes):
        h = 46 + 36 * len(tabs) + 6
        n.append(rect(4, y, 352, h, "dg-lane" + (" host" if i < 2 else ""), 12))
        n.append(txt(18, y + 24, t, "dg-t"))
        n.append(txt(140, y + 24, s, "dg-s"))
        for j, tb in enumerate(tabs):
            n.append(box(18, y + 38 + j * 36, 324, 30, tb, cls="dg-chip" + (" " + k if k else ""), center=True, tcls="dg-c"))
        y += h + 10
    n.append(txt(6, y + 8, L("Your tabs: closed unless “Can use my tabs”.", "თქვენი ტაბები დახურულია, თუ არ ჩართავთ", "Ваши вкладки закрыты без «Мои вкладки»."), "dg-s"))
    n.append(txt(6, y + 25, L("Private tabs and lb:// pages: never.", "„ჩემს ტაბებს“. პირადი და lb://: არასდროს.", "Приватные вкладки и lb://: никогда."), "dg-s"))
    narrow = svg(u, 360, y + 34, title, desc, "".join(n), "narrow")
    cap = L("The agent's tab is parked: its bounds sit outside the window, so the page keeps rendering, and "
            "clicks, typing and screenshots work without the tab ever coming to the front.",
            "აგენტის ტაბი „გაყვანილია“: მისი საზღვრები ფანჯრის გარეთაა, ამიტომ გვერდი იხატება და "
            "დაწკაპება, აკრეფა და სკრინშოტი ისე მუშაობს, რომ ტაბი წინ არასდროს გამოდის.",
            "Вкладка агента вынесена за пределы окна, поэтому страница продолжает рендериться, а клики, ввод текста и скриншоты "
            "работают, даже если вкладка ни разу не выходит на передний план.")
    return figure(wide, narrow, cap)


# ---------------------------------------------------------------- 4. sync
def sync(L):
    title = L("How sync is encrypted", "როგორ იშიფრება სინქრონიზაცია", "Как шифруется синхронизация")
    desc = L("On your device, the passphrase and a salt from the server go through PBKDF2-SHA256 with 210,000 rounds to make a "
             "key. Each item is sealed with AES-256-GCM and stored under an HMAC name. The server keeps only ciphertext. "
             "Another device with the same passphrase derives the same key and opens the items.",
             "თქვენს მოწყობილობაზე საიდუმლო ფრაზა და სერვერის მარილი PBKDF2-SHA256-ით, 210 000 რაუნდით, გასაღებად იქცევა. "
             "თითოეული ჩანაწერი AES-256-GCM-ით იშიფრება და HMAC სახელით ინახება. სერვერზე მხოლოდ შიფრია. მეორე მოწყობილობა "
             "იმავე ფრაზით იმავე გასაღებს იღებს და ჩანაწერებს ხსნის.",
             "На вашем устройстве кодовая фраза и соль с сервера проходят 210 000 раундов PBKDF2-SHA256 и дают ключ. Каждая запись "
             "шифруется AES-256-GCM и хранится под HMAC-именем. На сервере лежит только шифротекст. Другое устройство с той же "
             "фразой получает тот же ключ и открывает записи.")
    a = [(L("Passphrase", "საიდუმლო ფრაზა", "Кодовая фраза"), L("never leaves the device", "არსად იგზავნება", "никуда не уходит")),
         ("PBKDF2-SHA256", L("210,000 rounds + salt", "210 000 რაუნდი, მარილი", "210 000 раундов + соль")),
         ("AES-256-GCM", L("nonce · ciphertext · tag", "nonce · შიფრი · tag", "nonce · шифр · tag"))]
    srv = (L("Sync server", "სინქრ. სერვერი", "Сервер синхронизации"),
           [L("HMAC name → ciphertext", "HMAC სახელი → შიფრი", "HMAC-имя → шифротекст"), L("cannot read your data", "მონაცემებს ვერ ხედავს", "не может прочесть данные")])
    dev_b = (L("Your other device", "სხვა მოწყობილობა", "Другое устройство"),
             [L("same passphrase → same key", "იგივე ფრაზა → გასაღები", "та же фраза → тот же ключ"), L("decrypts and checks the tag", "ხსნის და ამოწმებს tag-ს", "открывает, проверяет tag")])
    # --- wide
    u = "syw"
    b = []
    b.append(rect(10, 10, 600, 140, "dg-lane host", 14))
    b.append(txt(26, 36, L("This device", "ეს მოწყობილობა", "Это устройство"), "dg-l"))
    for i, (t, s) in enumerate(a):
        x = 26 + i * 196
        b.append(box(x, 52, 176, 72, t, s, "dg-host", pad=14))
        if i: b.append(line(f"M{x - 16} 88 H{x}", u))
    b.append(box(650, 46, 210, 84, srv[0], srv[1], "dg-ext", pad=14))
    b.append(box(900, 46, 210, 84, dev_b[0], dev_b[1], "dg-host", pad=14))
    b.append(line("M602 88 H650", u))
    b.append(line("M860 88 H900", u))
    b.append(txt(26, 176, L("Bookmarks, passwords, autofill, settings and extensions; synced every 2 minutes. Windows (CNG) and Linux "
                            "(OpenSSL) write identical bytes.",
                            "სანიშნეები, პაროლები, ავტოშევსება, პარამეტრები და გაფართოებები; ყოველ 2 წუთში. Windows (CNG) და Linux "
                            "(OpenSSL) ერთნაირ ბაიტებს წერს.",
                            "Закладки, пароли, автозаполнение, настройки и расширения, каждые 2 минуты. Windows (CNG) и Linux "
                            "(OpenSSL) пишут одинаковые байты."), "dg-s"))
    wide = svg(u, 1120, 190, title, desc, "".join(b), "wide")
    # --- narrow
    u = "syn"
    n = []
    y = 4
    n.append(rect(4, y, 352, 286, "dg-lane host", 14))
    n.append(txt(18, y + 26, L("This device", "ეს მოწყობილობა", "Это устройство"), "dg-l"))
    y += 40
    for i, (t, s) in enumerate(a):
        n.append(box(18, y, 324, 60, t, s, "dg-host", pad=14))
        if i < 2: n.append(line(f"M180 {y + 60} V{y + 80}", u))
        y += 80
    y = 290
    n.append(line(f"M180 {y} V{y + 24}", u))
    n.append(box(4, y + 28, 352, 76, srv[0], srv[1], "dg-ext", pad=14))
    n.append(line(f"M180 {y + 104} V{y + 128}", u))
    n.append(box(4, y + 132, 352, 76, dev_b[0], dev_b[1], "dg-host", pad=14))
    narrow = svg(u, 360, y + 212, title, desc, "".join(n), "narrow")
    cap = L("If you forget the passphrase, nobody can recover the data, including us. A wrong passphrase is refused instead of "
            "silently creating a second vault.",
            "თუ ფრაზა დაგავიწყდათ, მონაცემებს ვერავინ აღადგენს, მათ შორის ჩვენც. არასწორ ფრაზაზე ბრაუზერი უარს ამბობს და "
            "ჩუმად მეორე საცავს არ ქმნის.",
            "Если вы забудете фразу, данные не сможет восстановить никто, включая нас. Неверную фразу браузер отклоняет и не "
            "создаёт молча второе хранилище.")
    return figure(wide, narrow, cap)


# ---------------------------------------------------------------- 5. other browsers (mini stacks)
def others(L):
    UI = lambda s: (s, "ui")
    X = lambda s: (s, "x")
    E = lambda s: (s, "eng")
    O = lambda s: (s, "os")
    cards = [
        ("Light Browser · Windows", [UI(L("C++ / Win32 shell", "C++ / Win32 გარსი", "оболочка C++ / Win32")),
                                     X(L("blocker · privacy · AI", "ბლოკერი · დაცვა · AI", "блокировщик · защита · ИИ")),
                                     O("WebView2 · Chromium")], 2),
        ("Light Browser · Linux", [UI(L("GTK4 + libadwaita shell", "GTK4 + libadwaita გარსი", "оболочка GTK4 + libadwaita")),
                                   X(L("blocker · sync", "ბლოკერი · სინქრ.", "блокировщик · синхр.")),
                                   O("WebKitGTK 6.0")], 2),
        ("Google Chrome", [UI("Views UI (C++)"), X(L("Google account · Gemini", "Google ანგარიში · Gemini", "аккаунт Google · Gemini")),
                           E("Chromium (Blink, V8)")], None),
        ("Microsoft Edge", [UI("Chromium UI + WebUI"), X(L("Microsoft services · Copilot", "Microsoft · Copilot", "Microsoft · Copilot")),
                            E("Chromium")], None),
        ("Brave", [UI("Chromium UI"), X("Shields (adblock-rust) · Leo"),
                   E("Chromium")], None),
        ("Opera", [UI(L("own UI layer", "საკუთარი UI ფენა", "свой слой UI")), X(L("VPN proxy · blocker · Aria", "VPN პროქსი · ბლოკერი · Aria", "VPN · блокировщик · Aria")),
                   E("Chromium")], None),
        ("Mozilla Firefox", [UI(L("own UI (HTML/JS)", "საკუთარი UI (HTML/JS)", "свой UI (HTML/JS)")), X(L("tracking protection", "თვალთვალისგან დაცვა", "защита от слежки")),
                             E(L("Gecko · Rust parts", "Gecko · Rust ნაწილები", "Gecko · части на Rust"))], None),
    ]
    out = []
    for i, (name, layers, ship) in enumerate(cards):
        h = 40 + len(layers) * 40 + 10
        b = [txt(8, 24, name, "dg-t")]
        y = 38
        for lab, kind in layers:
            b.append(box(8, y, 184, 34, lab, cls={"ui": "dg-box", "x": "dg-host", "eng": "dg-eng", "os": "dg-shared"}[kind], center=True, tcls="dg-c"))
            y += 40
        top = 38; n_in = ship if ship is not None else len(layers)
        bot = 38 + n_in * 40 - 6
        b.append(f'<path d="M198 {top} h7 V{bot} h-7" class="dg-brk"/>')
        mid = (top + bot) / 2
        b.append(txt(213, mid - 3, L("in the", "ბრაუზერის", "входит"), "dg-s"))
        b.append(txt(213, mid + 13, L("download", "პაკეტში", "в пакет"), "dg-s"))
        if ship is not None:
            t2 = 38 + ship * 40; b2 = 38 + len(layers) * 40 - 6
            m2 = (t2 + b2) / 2
            b.append(f'<path d="M198 {t2} h7 V{b2} h-7" class="dg-brk acc"/>')
            b.append(txt(213, m2 - 3, L("from the", "სისტემის", "из"), "dg-s ok-t"))
            b.append(txt(213, m2 + 13, L("system", "ძრავი", "системы"), "dg-s ok-t"))
        cls = " me" if ship is not None else ""
        out.append(f'<div class="mini{cls}"><svg viewBox="0 0 282 {h}" role="img" aria-label="{esc(name)}: '
                   f'{esc(", ".join(l for l, _ in layers))}">{"".join(b)}</svg></div>')
    return '<div class="minis">' + "".join(out) + "</div>"



# ---------------------------------------------------------------- 6. linux
def linux(L):
    title = L("Windows and Linux builds side by side", "Windows-ისა და Linux-ის ვერსიები გვერდიგვერდ", "Сборки для Windows и Linux рядом")
    desc = L("Both builds share one core: sync and its encryption format, the filter-rule parser, the internal pages, the media-ad "
             "scripts and the settings files. Windows puts it on a Win32 shell, CNG and WinHTTP, and WebView2 (Chromium). Linux puts "
             "it on a GTK4 shell, OpenSSL, libcurl and libsecret, and WebKitGTK.",
             "ორივე ვერსიას ერთი ბირთვი აქვს: სინქრონიზაცია და დაშიფვრის ფორმატი, ფილტრის წესების დამმუშავებელი, შიდა გვერდები, "
             "რეკლამის სკრიპტები და პარამეტრების ფაილები. Windows-ზე ის Win32 გარსზე, CNG-სა და WinHTTP-ზე და WebView2-ზე (Chromium) "
             "დგას, Linux-ზე კი GTK4 გარსზე, OpenSSL-ზე, libcurl-სა და libsecret-ზე და WebKitGTK-ზე.",
             "У обеих сборок одно ядро: синхронизация и её формат шифрования, парсер правил фильтрации, внутренние страницы, скрипты "
             "против рекламы в видео и файлы настроек. В Windows оно работает на оболочке Win32, CNG и WinHTTP и WebView2 (Chromium), "
             "в Linux на оболочке GTK4, OpenSSL, libcurl, libsecret и WebKitGTK.")
    # (wide label, narrow title, narrow sub, class)
    win = [(L("Win32 + GDI shell", "Win32 + GDI გარსი", "Оболочка Win32 + GDI"), "Win32 + GDI", L("shell", "გარსი", "оболочка"), "dg-host"),
           ("CNG · DPAPI · WinHTTP", "CNG", "DPAPI · WinHTTP", "dg-box"),
           ("WebView2 · Chromium", "WebView2 · Chromium", L("system engine", "სისტემის ძრავი", "системный движок"), "dg-shared")]
    lin = [(L("GTK4 + libadwaita shell", "GTK4 + libadwaita გარსი", "Оболочка GTK4 + libadwaita"), "GTK4 + libadwaita", L("shell", "გარსი", "оболочка"), "dg-host"),
           ("OpenSSL · libcurl · libsecret", "OpenSSL", "libcurl · libsecret", "dg-box"),
           ("WebKitGTK 6.0", "WebKitGTK 6.0", L("system engine", "სისტემის ძრავი", "системный движок"), "dg-shared")]
    core = L("Shared core", "საერთო ბირთვი", "Общее ядро")
    core_s = L("sync + E2E format · filter rules · lb:// pages · media-ad scripts · settings and session files",
               "სინქრონიზაცია და დაშიფვრა · ფილტრის წესები · lb:// გვერდები · რეკლამის სკრიპტები · პარამეტრები",
               "синхронизация и формат E2E · правила фильтров · страницы lb:// · скрипты против рекламы · файлы настроек и сессий")
    core_n = [L("sync + E2E format · filter rules", "სინქრონიზაცია · ფილტრის წესები", "синхронизация, E2E · правила фильтров"),
              L("lb:// pages · media-ad scripts", "lb:// გვერდები · რეკლამის სკრიპტები", "страницы lb:// · скрипты от рекламы"),
              L("settings and session files", "პარამეტრები და სესიის ფაილები", "файлы настроек и сессий")]
    # --- wide
    u = "lxw"
    b = [txt(20, 18, "Windows", "dg-l"), txt(600, 18, "Linux", "dg-l")]
    b.append(box(10, 28, 520, 48, win[0][0], cls="dg-host", center=True))
    b.append(box(590, 28, 520, 48, lin[0][0], cls="dg-host", center=True))
    b.append(box(10, 90, 1100, 62, core, core_s, "dg-host", center=True))
    b.append(box(10, 166, 520, 44, win[1][0], cls=win[1][3], center=True))
    b.append(box(590, 166, 520, 44, lin[1][0], cls=lin[1][3], center=True))
    b.append(box(10, 224, 520, 48, win[2][0], L("system engine, updated by Microsoft", "სისტემის ძრავი, ანახლებს Microsoft", "системный движок, обновляет Microsoft"), win[2][3], center=True))
    b.append(box(590, 224, 520, 48, lin[2][0], L("system engine, from your distribution", "სისტემის ძრავი, დისტრიბუტივიდან", "системный движок из вашего дистрибутива"), lin[2][3], center=True))
    wide = svg(u, 1120, 276, title, desc, "".join(b), "wide")
    # --- narrow
    u = "lxn"
    n = [txt(8, 14, "Windows", "dg-l"), txt(188, 14, "Linux", "dg-l")]
    def col(x, items):
        o = [box(x, 22, 168, 54, items[0][1], items[0][2], items[0][3], center=True, tcls="dg-t sm")]
        o.append(box(x, 172, 168, 54, items[1][1], items[1][2], items[1][3], center=True, tcls="dg-t sm"))
        o.append(box(x, 234, 168, 54, items[2][1], items[2][2], items[2][3], center=True, tcls="dg-t sm"))
        return o
    n += col(4, win) + col(188, lin)
    n.append(box(4, 84, 352, 80, core, core_n, "dg-host", center=True))
    narrow = svg(u, 360, 292, title, desc, "".join(n), "narrow")
    cap = L("Because both builds write identical bytes for synced items, one account moves between Windows and Linux.",
            "ორივე ვერსია სინქრონიზებულ ჩანაწერებს ერთნაირი ბაიტებით წერს, ამიტომ ერთი ანგარიში Windows-სა და Linux-ს შორის გადადის.",
            "Обе сборки записывают синхронизируемые данные одинаковыми байтами, поэтому один аккаунт работает и в Windows, и в Linux.")
    return figure(wide, narrow, cap)

# ---------------------------------------------------------------- content
def page(lang):
    L = lambda en, ka, ru: {"en": en, "ka": ka, "ru": ru}[lang]

    toc = [("#big-picture", L("The big picture", "საერთო სურათი", "Общая схема")), ("#open-a-page", L("Opening a page", "გვერდის გახსნა", "Открытие страницы")),
           ("#agents", L("AI agents", "AI აგენტები", "ИИ-агенты")), ("#sync", L("Sync", "სინქრონიზაცია", "Синхронизация")),
           ("#others", L("Other browsers", "სხვა ბრაუზერები", "Другие браузеры")), ("#linux", "Linux")]
    toc_html = '      <nav class="toc" aria-label="' + L("On this page", "ამ გვერდზე", "На этой странице") + '">' + "".join(f'<a href="{h}">{t}</a>' for h, t in toc) + "</nav>"

    head = page_head(L("How it works", "როგორ მუშაობს", "Как это устроено"),
                     L("A small shell on an engine you already have.", "პატარა გარსი ძრავზე, რომელიც უკვე გაქვთ.", "Небольшая оболочка на движке, который у вас уже есть."),
                     L("Light Browser does not bundle a browser engine. It is a native C++ program that draws its own window and "
                       "runs every tab in the Chromium engine Windows already ships (Microsoft Edge WebView2), or WebKitGTK on Linux. "
                       "The diagrams below show what each part does and how the parts talk to each other.",
                       "Light Browser ვებ-ძრავს თან არ ატარებს. ეს არის C++ პროგრამა, რომელიც საკუთარ ფანჯარას თავად ხატავს, "
                       "ტაბებს კი უშვებს Chromium-ის ძრავში, რომელიც Windows-ს უკვე აქვს (Microsoft Edge WebView2), Linux-ზე კი "
                       "WebKitGTK-ში. ქვემოთ ნაჩვენებია, რას აკეთებს თითოეული ნაწილი და როგორ უკავშირდება ისინი ერთმანეთს.",
                       "Light Browser не несёт с собой браузерный движок. Это нативная программа на C++, которая сама рисует своё окно, "
                       "а каждую вкладку запускает в движке Chromium, уже встроенном в Windows (Microsoft Edge WebView2), или в WebKitGTK "
                       "в Linux. Схемы ниже показывают, что делает каждая часть и как части связаны между собой."),
                     toc_html)

    # big picture cards
    bp_cards = [
        ("Win32", L("The host draws the browser", "ბრაუზერს პროცესი ხატავს", "Интерфейс рисует сам процесс"),
         L("Tab strip, toolbar, menus, find bar and the save-password bar are plain Win32 windows painted by Light Browser. "
           "Only page content is web content. lb:// pages are HTML strings compiled into the .exe and talk to the host through messages.",
           "ტაბების ზოლი, ხელსაწყოები, მენიუები, ძებნის და პაროლის ზოლები ჩვეულებრივი Win32 ფანჯრებია, რომლებსაც Light Browser "
           "თავად ხატავს. ვებ-კონტენტი მხოლოდ გვერდია. lb:// გვერდები .exe-ში ჩაშენებული HTML-ია და პროცესს შეტყობინებებით ელაპარაკება.",
           "Панель вкладок, панель инструментов, меню, строка поиска и панель сохранения пароля являются обычными окнами Win32, которые рисует "
           "Light Browser. Веб-контентом является только сама страница. Страницы lb:// представляют собой HTML-строки, вкомпилированные в .exe; "
           "с процессом они общаются через сообщения.")),
        ("WebView2", L("One engine, many profiles", "ერთი ძრავი, ბევრი პროფილი", "Один движок, много профилей"),
         L("All tabs share one WebView2 environment: one browser process, one network stack. Privacy levels and personas are separate "
           "WebView2 profiles inside it, each with its own cookies, storage and cache; Private-family tabs use InPrivate profiles that vanish with the last tab.",
           "ყველა ტაბი ერთ WebView2 გარემოს იზიარებს: ერთი ბრაუზერის პროცესი, ერთი ქსელი. დაცვის დონეები და პერსონები მის შიგნით "
           "ცალკე WebView2 პროფილებია, საკუთარი cookie-ებით, საცავით და ქეშით; პირადი ტაბები InPrivate პროფილს იყენებს, რომელიც ბოლო ტაბთან ერთად ქრება.",
           "Все вкладки делят одну среду WebView2: один процесс браузера и один сетевой стек. Уровни приватности и персоны устроены внутри неё "
           "как отдельные профили WebView2, у каждого свои cookie, хранилище и кэш; приватные вкладки используют профили InPrivate, "
           "которые исчезают вместе с последней такой вкладкой.")),
        ("Edge Update", L("Why the download is 8 MB", "რატომ არის 8 მეგაბაიტი", "Почему загрузка весит 8 МБ"),
         L("The WebView2 Runtime comes with Windows 11 and is kept current by Microsoft, independently of us. On our test PC its folder is "
           "the same set of files as Edge's (hard links): the engine is on disk once, whichever of the two you use.",
           "WebView2 Runtime Windows 11-ს მოყვება და მას Microsoft ანახლებს, ჩვენგან დამოუკიდებლად. ჩვენს სატესტო კომპიუტერზე მისი "
           "საქაღალდე იგივე ფაილებია, რაც Edge-ისა (hard link-ები): ძრავი დისკზე ერთხელ წერია და ორივე მას იყენებს.",
           "WebView2 Runtime входит в Windows 11, и Microsoft обновляет его независимо от нас. На нашем тестовом ПК его папка состоит "
           "из тех же файлов, что и папка Edge (жёсткие ссылки), так что движок лежит на диске один раз, чем бы из двух вы ни пользовались.")),
    ]
    cards_html = "\n".join(f'        <div class="card"><span class="tag">{t}</span><h3>{h}</h3><p>{p}</p></div>' for t, h, p in bp_cards)

    ag_cards = [
        (L("Separate by default", "თავიდანვე გამიჯნული", "Изоляция по умолчанию"),
         L("Each session has its own port (47801, 47802 …), its own one-time key and its own tabs. The server listens on 127.0.0.1 only "
           "and refuses any request with an Origin header, so a web page cannot talk to it.",
           "თითო სესიას საკუთარი პორტი (47801, 47802 …), ერთჯერადი გასაღები და ტაბები აქვს. სერვერი მხოლოდ 127.0.0.1-ს უსმენს და "
           "Origin სათაურიან ყველა მოთხოვნას უარყოფს, ამიტომ ვებგვერდი მას ვერ დაუკავშირდება.",
           "У каждой сессии свой порт (47801, 47802 …), свой одноразовый ключ и свои вкладки. Сервер слушает только 127.0.0.1 и "
           "отклоняет любой запрос с заголовком Origin, поэтому веб-страница не может к нему обратиться.")),
        (L("Real input, real pages", "ნამდვილი შეყვანა, ნამდვილი გვერდები", "Настоящий ввод, настоящие страницы"),
         L("Clicks and typing are real input events sent through the DevTools protocol; screenshots come from the renderer. "
           "Because the tab keeps rendering off-screen, this works while you browse in another tab.",
           "დაწკაპება და აკრეფა DevTools პროტოკოლით გაგზავნილი ნამდვილი შეყვანის მოვლენებია, სკრინშოტი კი renderer-იდან მოდის. "
           "ტაბი ეკრანს მიღმაც იხატება, ამიტომ ეს მუშაობს მაშინაც, როცა სხვა ტაბში ხართ.",
           "Клики и ввод текста передаются как настоящие события ввода через протокол DevTools; скриншоты снимает рендерер. "
           "Вкладка рендерится и за пределами экрана, поэтому всё работает, пока вы сидите в другой вкладке.")),
        (L("You set the limits", "შეზღუდვებს თქვენ ადგენთ", "Лимиты задаёте вы"),
         L("Allowed sites cancel any navigation off the list, even one caused by a click or a redirect. Read-only blocks click, type and eval. "
           "“Ask me first” holds pay, buy, send, delete and similar actions until you answer.",
           "ნებადართული საიტები აუქმებს ყველა ნავიგაციას სიის გარეთ, დაწკაპებით ან გადამისამართებით გამოწვეულსაც. „მხოლოდ კითხვა“ "
           "კრძალავს დაწკაპებას, აკრეფას და eval-ს. „ჯერ მკითხე“ აჩერებს გადახდას, ყიდვას, გაგზავნას, წაშლას და მსგავსს, სანამ არ უპასუხებთ.",
           "Список разрешённых сайтов отменяет любой переход за его пределы, даже вызванный кликом или редиректом. «Только чтение» "
           "запрещает click, type и eval. «Сначала спроси меня» задерживает оплату, покупку, отправку, удаление и похожие действия, пока вы не ответите.")),
    ]
    ag_html = "\n".join(f'        <div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in ag_cards)

    # comparison table
    th = [L("Browser", "ბრაუზერი", "Браузер"), L("Engine", "ძრავი", "Движок"), L("Who ships the engine", "ვინ აწვდის ძრავს", "Кто поставляет движок"),
          L("Process model", "პროცესების მოდელი", "Модель процессов"), L("Built-in blocker", "ჩაშენებული ბლოკერი", "Встроенный блокировщик"),
          L("Installed size*", "ზომა დისკზე*", "Размер на диске*"), L("AI / automation", "AI / ავტომატიზაცია", "ИИ / автоматизация")]
    same = L("same as Chrome", "როგორც Chrome", "как у Chrome")
    bundled = L("bundled", "თან მოყვება", "в комплекте")
    rows = [
        ("Light Browser", L("Chromium via WebView2 (Windows), WebKitGTK (Linux)", "Chromium WebView2-ით (Windows), WebKitGTK (Linux)", "Chromium через WebView2 (Windows), WebKitGTK (Linux)"),
         L("the system: Microsoft keeps it updated", "სისტემა: ანახლებს Microsoft", "система: обновляет Microsoft"),
         L("WebView2's Chromium model: browser, GPU, network, renderer per site", "WebView2-ის Chromium მოდელი: ბრაუზერი, GPU, ქსელი, renderer საიტზე",
           "модель Chromium в WebView2: браузер, GPU, сеть, рендерер на сайт"),
         L("Yes: own host/URL rules + adblock-rust, EasyList hiding", "კი: საკუთარი წესები + adblock-rust, EasyList", "Да: свои правила хостов/URL + adblock-rust, скрытие EasyList"),
         "11 MB",
         L("per-session local API, lbai CLI, MCP server; agents get their own tabs", "სესიის ლოკალური API, lbai CLI, MCP სერვერი; აგენტს საკუთარი ტაბები",
           "локальный API на сессию, lbai CLI, MCP-сервер; у агентов свои вкладки"), True),
        ("Google Chrome", "Chromium (Blink, V8)", bundled,
         L("multi-process, site isolation", "მრავალპროცესიანი, საიტების იზოლაცია", "многопроцессная, изоляция сайтов"),
         L("No general blocker (filters abusive ads only)", "ზოგადი ბლოკერი არ აქვს (მხოლოდ აგრესიულ რეკლამას ფილტრავს)", "Общего блокировщика нет (фильтрует только навязчивую рекламу)"),
         "≈480 MB", L("Gemini; DevTools Protocol, WebDriver", "Gemini; DevTools Protocol, WebDriver", "Gemini; DevTools Protocol, WebDriver"), False),
        ("Microsoft Edge", "Chromium", L("bundled; on Windows the same files as WebView2", "თან მოყვება; Windows-ზე იგივე ფაილები, რაც WebView2", "в комплекте; в Windows те же файлы, что у WebView2"),
         same,
         L("Tracking prevention (tracker lists), no ad blocker", "თვალთვალისგან დაცვა (ტრეკერების სია), რეკლამის ბლოკერი არა", "Защита от слежения (списки трекеров), блокировщика рекламы нет"),
         "≈860 MB", "Copilot; DevTools Protocol, WebDriver", False),
        ("Brave", "Chromium", bundled, same,
         L("Yes: Shields, built on adblock-rust (the engine Light Browser also uses)", "კი: Shields, adblock-rust-ზე (იგივე ძრავი, რასაც Light Browser იყენებს)",
           "Да: Shields на adblock-rust (тот же движок использует Light Browser)"),
         "≈970 MB", "Leo; DevTools Protocol", False),
        ("Opera", "Chromium", bundled, same,
         L("Yes, plus a free “VPN” that is a browser proxy", "კი, და უფასო „VPN“, რომელიც ბრაუზერის პროქსია", "Да, плюс бесплатный «VPN», который на деле прокси в браузере"),
         "n/a", "Aria; DevTools Protocol", False),
        ("Mozilla Firefox", L("Gecko (with Rust components)", "Gecko (Rust კომპონენტებით)", "Gecko (с компонентами на Rust)"), bundled,
         L("multi-process, Fission site isolation", "მრავალპროცესიანი, Fission იზოლაცია", "многопроцессная, изоляция сайтов Fission"),
         L("Enhanced Tracking Protection (trackers, not all ads)", "Enhanced Tracking Protection (ტრეკერები, არა ყველა რეკლამა)", "Enhanced Tracking Protection (трекеры, но не вся реклама)"),
         "≈360 MB", L("AI chatbot sidebar; WebDriver BiDi", "AI ჩატბოტის პანელი; WebDriver BiDi", "боковая панель ИИ-чатбота; WebDriver BiDi"), False),
    ]
    trs = []
    for name, eng, who, proc, blk, size, ai, me in rows:
        trs.append(f'<tr{" class=\"me\"" if me else ""}><td><b>{name}</b></td><td>{eng}</td><td>{who}</td><td>{proc}</td><td>{blk}</td>'
                   f'<td class="sz">{size}</td><td>{ai}</td></tr>')
    cg = "".join(f'<col style="width:{w}%">' for w in (11, 13, 13, 16, 19, 8, 20))
    table = (f'<div class="tbl-wrap"><table class="data cmp"><colgroup>{cg}</colgroup><thead><tr>{"".join(f"<th>{h}</th>" for h in th)}</tr></thead>'
             f'<tbody>{"".join(trs)}</tbody></table></div>')
    tbl_cap = L("* Size of the installed program folder (current version) on our Windows 11 test PC, 30 November 2026: Chrome 158, "
                "Edge 158, Brave 1.89, Firefox, Light Browser 1.18; Opera was not measured (n/a). These are not download sizes: Chrome, Edge and Brave download a small stub that "
                "fetches the rest. Edge's folder and the WebView2 Runtime share the same files, so Light Browser adds 11 MB on top of an "
                "engine that is already there.",
                "* დაინსტალირებული პროგრამის საქაღალდის ზომა (მიმდინარე ვერსია) ჩვენს Windows 11 სატესტო კომპიუტერზე, 2026 წლის "
                "30 ნოემბერი: Chrome 158, Edge 158, Brave 1.89, Firefox, Light Browser 1.18; Opera არ გაგვიზომავს (n/a). ეს ჩამოტვირთვის ზომა არ არის: Chrome, "
                "Edge და Brave პატარა ჩამტვირთავს იწერს, რომელიც დანარჩენს თავად იღებს. Edge-ის საქაღალდე და WebView2 Runtime ერთსა "
                "და იმავე ფაილებს იზიარებს, ამიტომ Light Browser უკვე არსებულ ძრავს მხოლოდ 11 MB-ს უმატებს.",
                "* Размер папки установленной программы (текущая версия) на нашем тестовом ПК с Windows 11, 30 ноября 2026 г.: Chrome 158, "
                "Edge 158, Brave 1.89, Firefox, Light Browser 1.18; Opera мы не измеряли (n/a). Это не размер загрузки: Chrome, Edge и Brave "
                "скачивают небольшой загрузчик, который докачивает остальное. Папка Edge и WebView2 Runtime используют одни и те же файлы, "
                "поэтому Light Browser добавляет 11 MB к движку, который уже есть в системе.")

    gives = [
        (L("It follows the system engine", "ის სისტემის ძრავს მიჰყვება", "Он зависит от системного движка"),
         L("The Chromium version is whatever WebView2 Runtime Windows has. Security fixes arrive on Edge's schedule, and on an "
           "old or broken runtime Light Browser cannot fix it for you.",
           "Chromium-ის ვერსია ისაა, რაც Windows-ის WebView2 Runtime-შია. უსაფრთხოების შესწორებები Edge-ის გრაფიკით მოდის; "
           "ძველ ან დაზიანებულ runtime-ს Light Browser ვერ შეაკეთებს.",
           "Версия Chromium та, что стоит в WebView2 Runtime вашей Windows. Исправления безопасности приходят по графику Edge, "
           "а старый или повреждённый runtime Light Browser за вас не починит.")),
        (L("No engine patches", "ძრავის შეცვლა შეუძლებელია", "Движок не изменить"),
         L("Brave and Opera change Chromium itself. We can only use what WebView2 exposes: no DNS over TLS, one proxy for the whole browser "
           "(hence the local relay), no Bluetooth or USB permission prompts, and the request hook is a synchronous call per request.",
           "Brave და Opera თავად Chromium-ს ცვლის. ჩვენ მხოლოდ იმას ვიყენებთ, რასაც WebView2 გვაძლევს: DNS over TLS არ არის, პროქსი ერთია "
           "მთელ ბრაუზერზე (ამიტომაა ლოკალური რელე), Bluetooth-ისა და USB-ის ნებართვები არ არის, ფილტრი კი ყოველ მოთხოვნაზე სინქრონული გამოძახებაა.",
           "Brave и Opera меняют сам Chromium. Мы можем использовать только то, что открывает WebView2: нет DNS over TLS, один прокси на весь "
           "браузер (отсюда локальный ретранслятор), нет запросов разрешений Bluetooth и USB, а фильтр запросов делает синхронный вызов на каждый запрос.")),
        (L("Linux is a different engine", "Linux-ზე სხვა ძრავია", "В Linux другой движок"),
         L("WebKitGTK renders some sites differently from Chromium, cannot run Chrome extensions, and gives fewer hooks (see below).",
           "WebKitGTK ზოგ საიტს Chromium-ისგან განსხვავებულად ხატავს, Chrome-ის გაფართოებებს ვერ უშვებს და ნაკლებ შესაძლებლობას იძლევა (იხილეთ ქვემოთ).",
           "WebKitGTK отображает некоторые сайты не так, как Chromium, не запускает расширения Chrome и даёт меньше точек вмешательства (см. ниже).")),
    ]
    gives_html = "\n".join(f'        <div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in gives)

    # linux
    lx_rows = [
        (L("Shell", "გარსი", "Оболочка"), L("Win32 + GDI, drawn by the app", "Win32 + GDI, ხატავს აპლიკაცია", "Win32 + GDI, рисует само приложение"), "GTK4 + libadwaita"),
        (L("Engine", "ძრავი", "Движок"), "WebView2 (Chromium)", L("WebKitGTK 6.0, from your distribution", "WebKitGTK 6.0, დისტრიბუტივიდან", "WebKitGTK 6.0 из вашего дистрибутива")),
        (L("Ad blocking", "რეკლამის ბლოკი", "Блокировка рекламы"), L("per-request hook + adblock-rust", "ფილტრი ყოველ მოთხოვნაზე + adblock-rust", "фильтр каждого запроса + adblock-rust"),
         L("same host/URL rules compiled into a WebKit content filter; EasyList hiding", "იგივე წესები WebKit-ის content filter-ად; EasyList",
           "те же правила хостов/URL, собранные в content filter WebKit; скрытие EasyList")),
        (L("Sync and passwords", "სინქრ. და პაროლები", "Синхронизация и пароли"), L("shared sync code · CNG, DPAPI", "საერთო კოდი · CNG, DPAPI", "общий код синхронизации · CNG, DPAPI"),
         L("shared sync code · OpenSSL, libcurl, Secret Service", "საერთო კოდი · OpenSSL, libcurl, Secret Service", "общий код синхронизации · OpenSSL, libcurl, Secret Service")),
        (L("Internal pages", "შიდა გვერდები", "Внутренние страницы"), L("lb:// HTML in the .exe", "lb:// HTML .exe-ში", "HTML lb:// внутри .exe"),
         L("same HTML via a small window.chrome.webview shim", "იგივე HTML, window.chrome.webview-ის მცირე შიმით", "тот же HTML через небольшую прослойку window.chrome.webview")),
        (L("Privacy levels, AI sessions, Tor", "დაცვის დონეები, AI, Tor", "Уровни приватности, ИИ-сессии, Tor"), L("yes", "კი", "да"), L("not yet", "ჯერ არა", "пока нет")),
        (L("Updates", "განახლება", "Обновления"), L("installs itself, SHA-256 checked", "თავად ინსტალირდება, SHA-256", "ставит сам, с проверкой SHA-256"),
         L("tells you a new version exists", "გატყობინებთ ახალ ვერსიაზე", "сообщает о новой версии")),
    ]
    lx_tr = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in lx_rows)
    lx_table = (f'<div class="tbl-wrap"><table class="data"><thead><tr><th></th><th>Windows</th><th>Linux</th></tr></thead>'
                f'<tbody>{lx_tr}</tbody></table></div>')

    main = head + f'''
    <section class="block arch" id="big-picture">
      <header class="sec-h"><p class="kicker">01</p><h2>{L("The big picture", "საერთო სურათი", "Общая схема")}</h2>
        <p class="intro">{L("Two kinds of process run when you use Light Browser: one of ours, and the engine's, which are the same processes Microsoft Edge runs.",
                            "Light Browser-ის მუშაობისას ორი სახის პროცესი ეშვება: ერთი ჩვენი და ძრავის პროცესები, იგივე, რასაც Microsoft Edge უშვებს.",
                            "Когда вы пользуетесь Light Browser, работают процессы двух видов: один наш и процессы движка, те же, что запускает Microsoft Edge.")}</p></header>
{big_picture(L)}
      <div class="cards arch-cards">
{cards_html}
      </div>
    </section>

    <section class="block arch" id="open-a-page">
      <header class="sec-h"><p class="kicker">02</p><h2>{L("What happens when you open a page", "რა ხდება, როცა გვერდს ხსნით", "Что происходит, когда вы открываете страницу")}</h2>
        <p class="intro">{L("Blocking happens before a request leaves your PC. The privacy level is fixed even earlier, because a tab is created inside its level's profile.",
                            "დაბლოკვა ხდება მანამ, სანამ მოთხოვნა კომპიუტერს დატოვებს. დაცვის დონე კიდევ უფრო ადრე წყდება, რადგან ტაბი თავისი დონის პროფილში იქმნება.",
                            "Блокировка срабатывает до того, как запрос покинет ваш ПК. Уровень приватности задаётся ещё раньше: вкладка создаётся сразу в профиле своего уровня.")}</p></header>
{page_load(L)}
      <h3 class="arch-h3">{L("Then, when you switch to another tab", "შემდეგ, როცა სხვა ტაბზე გადადიხართ", "Когда вы переключаетесь на другую вкладку")}</h3>
{tab_life(L)}
    </section>

    <section class="block arch" id="agents">
      <header class="sec-h"><p class="kicker">03</p><h2>{L("How an AI agent drives a tab", "როგორ მართავს AI აგენტი ტაბს", "Как ИИ-агент управляет вкладкой")}</h2>
        <p class="intro">{L("An agent gets a session with its own port, key and tabs, and no access to the rest of your browser.",
                            "აგენტი იღებს სესიას საკუთარი პორტით, გასაღებითა და ტაბებით, თქვენი ბრაუზერის დანარჩენ ნაწილზე წვდომის გარეშე.",
                            "Агент получает сессию со своим портом, ключом и вкладками, без доступа к остальному браузеру.")}</p></header>
{agent(L)}
      <div class="cards arch-cards">
{ag_html}
      </div>
      <p class="arch-more"><a href="{href("ai/", lang)}">{L("AI agents in detail", "AI აგენტები დაწვრილებით", "Подробнее об ИИ-агентах")} →</a></p>
    </section>

    <section class="block arch" id="sync">
      <header class="sec-h"><p class="kicker">04</p><h2>{L("Sync, encrypted on your device", "სინქრონიზაცია, დაშიფრული თქვენთან", "Синхронизация с шифрованием на устройстве")}</h2>
        <p class="intro">{L("The key is made from your passphrase on your device, and the server only stores data encrypted with it.",
                            "გასაღები თქვენი ფრაზიდან თქვენსავე მოწყობილობაზე იქმნება, სერვერი კი მხოლოდ ამ გასაღებით დაშიფრულ მონაცემებს ინახავს.",
                            "Ключ создаётся из вашей кодовой фразы на вашем устройстве, а сервер хранит только данные, зашифрованные этим ключом.")}</p></header>
{sync(L)}
    </section>

    <section class="block arch" id="others">
      <header class="sec-h"><p class="kicker">05</p><h2>{L("How other browsers are built", "როგორ არის აწყობილი სხვა ბრაუზერები", "Как устроены другие браузеры")}</h2>
        <p class="intro">{L("Almost every browser is Chromium underneath. They differ in who ships the engine, what is built on top, and how big the result is.",
                            "თითქმის ყველა ბრაუზერის საფუძველი Chromium-ია. ისინი განსხვავდება იმით, ვინ აწვდის ძრავს, რა შენდება მასზე და რა ზომისაა შედეგი.",
                            "Почти любой браузер построен на Chromium. Различаются они тем, кто поставляет движок, что сделано поверх него и сколько всё это весит.")}</p></header>
{others(L)}
      <ul class="dg-legend minis-legend">
        <li><svg viewBox="0 0 22 14" aria-hidden="true"><rect x="1" y="1" width="20" height="12" rx="3" class="dg-box"/></svg><span>{L("interface", "ინტერფეისი", "интерфейс")}</span></li>
        <li><svg viewBox="0 0 22 14" aria-hidden="true"><rect x="1" y="1" width="20" height="12" rx="3" class="dg-host"/></svg><span>{L("built-in extras", "ჩაშენებული დამატებები", "встроенные функции")}</span></li>
        <li><svg viewBox="0 0 22 14" aria-hidden="true"><rect x="1" y="1" width="20" height="12" rx="3" class="dg-eng"/></svg><span>{L("engine shipped by the browser", "ძრავი ბრაუზერთან ერთად", "движок в комплекте с браузером")}</span></li>
        <li><svg viewBox="0 0 22 14" aria-hidden="true"><rect x="1" y="1" width="20" height="12" rx="3" class="dg-shared"/></svg><span>{L("engine from the operating system", "ძრავი ოპერაციული სისტემიდან", "движок из операционной системы")}</span></li>
      </ul>
      <div class="arch-tbl">
{table}
        <p class="tbl-cap">{tbl_cap}</p>
      </div>
      <h3 class="arch-h3">{L("What Light Browser gives up", "რას თმობს Light Browser", "Чем жертвует Light Browser")}</h3>
      <div class="cards">
{gives_html}
      </div>
    </section>

    <section class="block arch" id="linux">
      <header class="sec-h"><p class="kicker">06</p><h2>{L("The Linux build", "Linux-ის ვერსია", "Сборка для Linux")}</h2>
        <p class="intro">{L("The Linux build is a GTK4 shell over WebKitGTK, the system engine, with no bundled Chromium. The sync, crypto format, filter rules and internal pages are shared code, so one account works on both.",
                            "Linux-ის ვერსია GTK4 გარსია სისტემურ ძრავზე, WebKitGTK-ზე, Chromium-ის გარეშე. სინქრონიზაცია, დაშიფვრის ფორმატი, ფილტრის წესები და შიდა გვერდები საერთო კოდია, ამიტომ ერთი ანგარიში ორივეზე მუშაობს.",
                            "Сборка для Linux представляет собой оболочку GTK4 поверх системного движка WebKitGTK, без встроенного Chromium. Синхронизация, формат шифрования, правила фильтров и внутренние страницы используют общий код, поэтому один аккаунт работает в обеих системах.")}</p></header>
{linux(L)}
      <div class="arch-tbl">
{lx_table}
      </div>
    </section>

{cta_band(lang)}'''

    title = L("How Light Browser works | WebView2 browser architecture",
              "როგორ მუშაობს Light Browser | ბრაუზერის არქიტექტურა",
              "Как устроен Light Browser | архитектура лёгкого браузера")
    desc = L("Light Browser is an 8 MB C++ browser for Windows and Linux on WebView2 (Chromium) or WebKitGTK. Diagrams: ad blocker, tab sleep, AI agents, sync.",
             "Light Browser 8 MB-იანი C++ ბრაუზერია Windows-ისა და Linux-ისთვის, WebView2 (Chromium) ან WebKitGTK ძრავზე: რეკლამის ბლოკერი, AI აგენტები, სინქრონიზაცია.",
             "Лёгкий браузер для Windows и Linux на WebView2 (Chromium) и WebKitGTK: схемы процессов, блокировщика рекламы, сна вкладок, ИИ-агентов и синхронизации.")
    return dict(title=title, desc=desc, main=main, cls="sub")
