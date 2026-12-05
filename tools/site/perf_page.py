# Performance page body: KPI tiles, memory line chart, comparison bars, screenshots, table views.
import json, os, re
import charts
from core import ICON, href, page_head, cta_band, ROOT

L2 = {
 "en": dict(kpi=[("52.7 MB", "memory per extra tab", "Chrome 266.8 MB · Edge 148.1 MB"),
                 ("22", "processes with 10 tabs", "Chrome 60 · Edge 27"),
                 ("0.64%", "CPU with 10 tabs open", "Chrome 4.7% · Edge 5.6%"),
                 ("166 ms", "cold start to window", "Chrome 245 ms · Edge 268 ms")],
            mem_t="Memory as you open tabs", mem_s="Private working set of the whole browser, median of 3 runs", tabs="tabs",
            cmp_h="Side by side", cmp_p="Lower is better in every chart. Hover or tap a bar for the exact value.",
            b=[("Startup", "launch to visible window", "ms", "start"),
               ("Memory with 10 tabs", "60 s after the 10th tab", "MB", "mem10"),
               ("Processes with 10 tabs", "every process the browser runs", "", "proc10"),
               ("CPU with 10 tabs", "share of all 16 CPU threads", "%", "cpu10"),
               ("Idle CPU, 1 tab", "over 60 s, effectively a tie", "%", "idle"),
               ("Same 10 tabs after 5 minutes", "in the background", "MB", "bg5")],
            shots_h="The browser's own task manager", tbl_sum="Full process tables and all measured numbers", full="Full screenshot", mb="MB", xtip=lambda n: f'{n} {"tab" if n == 1 else "tabs"}'),
 "ka": dict(kpi=[("52.7 MB", "მეხსიერება ყოველ ახალ ტაბზე", "Chrome 266.8 MB · Edge 148.1 MB"),
                 ("22", "პროცესი 10 ტაბზე", "Chrome 60 · Edge 27"),
                 ("0.64%", "პროცესორი 10 გახსნილ ტაბზე", "Chrome 4.7% · Edge 5.6%"),
                 ("166 მწმ", "გაშვება ფანჯრის გამოჩენამდე", "Chrome 245 მწმ · Edge 268 მწმ")],
            mem_t="მეხსიერება ტაბების გახსნისას", mem_s="მთელი ბრაუზერის პირადი სამუშაო ნაკრები, სამი გაშვების მედიანა", tabs="ტაბი",
            cmp_h="გვერდიგვერდ", cmp_p="ყველა დიაგრამაზე რაც ნაკლებია, მით უკეთესი. ზუსტი მნიშვნელობისთვის მიიტანეთ მაუსი ან შეეხეთ ზოლს.",
            b=[("გაშვება", "ფანჯრის გამოჩენამდე", "მწმ", "start"),
               ("მეხსიერება 10 ტაბზე", "მე-10 ტაბიდან 60 წამში", "MB", "mem10"),
               ("პროცესები 10 ტაბზე", "ბრაუზერის ყველა პროცესი", "", "proc10"),
               ("პროცესორი 10 ტაბზე", "16-ვე ნაკადიდან წილი", "%", "cpu10"),
               ("პროცესორი უმოქმედოდ, 1 ტაბი", "60 წამის განმავლობაში, პრაქტიკულად თანაბარი", "%", "idle"),
               ("იგივე 10 ტაბი 5 წუთის შემდეგ", "ფონურ რეჟიმში", "MB", "bg5")],
            shots_h="ბრაუზერის საკუთარი სამუშაო მენეჯერი", tbl_sum="პროცესების სრული ცხრილები და ყველა გაზომილი მონაცემი", full="სრული სკრინშოტი", mb="MB", xtip=None),
 "ru": dict(kpi=[("52.7 МБ", "памяти на каждую новую вкладку", "Chrome 266.8 МБ · Edge 148.1 МБ"),
                 ("22", "процесса при 10 вкладках", "Chrome 60 · Edge 27"),
                 ("0.64%", "CPU при 10 открытых вкладках", "Chrome 4.7% · Edge 5.6%"),
                 ("166 мс", "холодный запуск до окна", "Chrome 245 мс · Edge 268 мс")],
            mem_t="Память по мере открытия вкладок", mem_s="Приватный рабочий набор всего браузера, медиана трёх прогонов", tabs="число вкладок",
            cmp_h="Рядом друг с другом", cmp_p="На всех графиках чем меньше, тем лучше. Наведите курсор на полосу или коснитесь её, чтобы увидеть точное значение.",
            b=[("Запуск", "от старта до появления окна", "мс", "start"),
               ("Память при 10 вкладках", "через 60 с после 10-й вкладки", "МБ", "mem10"),
               ("Процессы при 10 вкладках", "все процессы браузера", "", "proc10"),
               ("CPU при 10 вкладках", "доля всех 16 потоков процессора", "%", "cpu10"),
               ("CPU в простое, 1 вкладка", "за 60 с, практически вровень", "%", "idle"),
               ("Те же 10 вкладок через 5 минут", "в фоне", "МБ", "bg5")],
            shots_h="Собственный диспетчер задач браузера", tbl_sum="Полные таблицы процессов и все измеренные значения", full="Полный скриншот", mb="МБ",
            xtip=lambda n: charts.ru_n(n, "вкладка", "вкладки", "вкладок")),
}
NAMES = ["Light Browser", "Chrome", "Edge"]

def _load():
    try: return json.load(open(os.path.join(ROOT, "data", "perf.json"), encoding="utf-8"))
    except Exception: return None

def _isnum(v): return bool(re.fullmatch(r"[\d.,\s%]+(MB|GB|KB|ms|მწმ|s|წმ|МБ|ГБ|КБ|мс|с)?", str(v).strip()))

def body(lang, s):
    t = L2[lang]; d = _load()
    if d:
        B = d["browsers"]; order = [B["lb"], B["chrome"], B["edge"]]
        mem = [[x["memoryByTabs"][k]["medianPwsMB"] for k in ("tabs1", "tabs5", "tabs10")] for x in order]
        val = {"start": [x["coldStartMs"]["median"] for x in order], "mem10": [m[2] for m in mem],
               "proc10": [x["memoryByTabs"]["tabs10"]["processes"] for x in order],
               "cpu10": [x["cpu10TabsPct"]["median"] for x in order], "idle": [x["idleCpu1TabPct"]["median"] for x in order]}
    else:
        mem = [[154, 403, 631], [166, 669, 2522], [180, 590, 1501]]
        val = {"start": [166, 245, 268], "mem10": [631, 2522, 1501], "proc10": [22, 60, 27], "cpu10": [0.64, 4.73, 5.6], "idle": [0.76, 0.70, 0.80]}
    val["bg5"] = [770, 2475, 1518]   # bench/RESULTS.md, 29 Nov
    nf = (lambda v: f"{v:,.0f}") if lang == "en" else (lambda v: f"{v:,.0f}".replace(",", " "))
    line = charts.line_chart(t["mem_t"], t["mem_s"], [1, 5, 10], t["tabs"], list(zip(NAMES, mem)), t["mb"], nf, W=960, xtip=t["xtip"])
    bars = []
    for title, sub, unit, key in t["b"]:
        f = (lambda v: f"{v:.2f}") if unit == "%" else nf
        bars.append(charts.rel_bars(title, sub, list(zip(NAMES, val[key])), unit, fmtv=f))

    gal_main = gal_more = tview = ""
    if d:
        imgs = d.get("site_images") or []
        def fig(x):
            src = f'<source type="image/webp" srcset="{x["webp"]}">' if x.get("webp") else ""
            return (f'<figure class="shotfig"><div class="frame"><picture>{src}<img src="{x["src"]}" width="{x.get("w", 1440)}" height="{x.get("h", 900)}" '
                    f'alt="{x.get("alt_" + lang, x.get("alt_en", ""))}" loading="lazy" decoding="async"></picture></div><figcaption>{x.get("cap_" + lang, x.get("cap_en", ""))}</figcaption></figure>')
        def tiles_fig(x):
            base = x["src"].rsplit(".", 1)[0]
            full = f'<a class="full-link" href="{x["src"]}" target="_blank" rel="noopener">{t["full"]} ↗</a>'
            return (f'<figure class="shotfig tiles"><div class="frame"><picture><source type="image/webp" srcset="{base}-tiles.webp"><img src="{base}-tiles.png" width="1120" height="300" '
                    f'alt="{x.get("alt_" + lang, x.get("alt_en", ""))}" loading="lazy" decoding="async"></picture></div><figcaption>{x.get("cap_" + lang, x.get("cap_en", ""))} {full}</figcaption></figure>')
        main_ = [x for x in imgs if "60s" in x["src"] or "5min" in x["src"]]
        rest = [x for x in imgs if ("10tabs" in x["src"] or "processes" in x["src"])]
        gal_main = '<div class="gal-tiles">' + "".join(tiles_fig(x) for x in main_) + "</div>"
        gal_more = '<div class="gal-two">' + "".join(fig(x).replace(' loading="lazy"', "") for x in rest) + "</div>"
        tbl = []
        for tb in d.get("site_tables") or []:
            th = "".join(f"<th>{c}</th>" for c in tb.get("cols_" + lang, tb.get("cols_en", [])))
            rows = "".join("<tr" + (' class="total"' if r.get("total") else "") + ">" + "".join(
                f'<td{" class=\"num\"" if i and _isnum(v) else ""}>{v}</td>'
                for i, v in enumerate(r.get("cells_" + lang, r["cells"]))) + "</tr>" for r in tb["rows"])
            tbl.append(f'<h3 class="tbl-h">{tb.get("title_" + lang, tb.get("title_en", ""))}</h3><div class="tbl-wrap"><table class="data"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div><p class="tbl-cap">{tb.get("cap_" + lang, tb.get("cap_en", ""))}</p>')
        tview = charts.table_view(t["tbl_sum"], "".join(tbl))

    why = "\n".join(f'        <div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in s["why"])
    honest = "".join(f"<li>{x}</li>" for x in s["honest"])
    tuned = "".join(f"<li>{x}</li>" for x in s.get("tuned", []))
    method = "".join(f"<li>{x}</li>" for x in s["method"])
    return page_head(s["k"], s["h1"], s["lead"], f'      <p class="updated">{s["date"]}</p>') + f"""
    <section class="block first">
      {charts.tiles(t["kpi"])}
      <div class="ch-grid one">{line}</div>
    </section>

    <section class="block">
      <header class="sec-h"><h2>{t["cmp_h"]}</h2><p class="intro">{t["cmp_p"]}</p></header>
      {charts.legend(NAMES)}
      <div class="bench-grid">
{chr(10).join(bars)}
      </div>
    </section>

    <section class="block" id="resources">
      <header class="sec-h"><h2>{t["shots_h"]}</h2><p class="intro">{s["rm_p"]}</p></header>
      {gal_main}
      {gal_more}
      {tview}
    </section>

    <section class="block">
      <header class="sec-h"><h2>{s["why_h"]}</h2></header>
      <div class="cards two">
{why}
      </div>
    </section>

    <section class="block">
      <div class="honest"><h3>{s["tuned_h"]}</h3><ul>{tuned}</ul></div>
      <div class="honest"><h3>{s["honest_h"]}</h3><ul>{honest}</ul></div>
      <div class="honest"><h3>{s["method_h"]}</h3><ul>{method}</ul></div>
    </section>

    <section class="block">
      <header class="sec-h"><h2>{s["ai_h"]}</h2><p class="intro">{s["ai_p"]}</p></header>
      <a class="btn ghost" href="{href("ai/", lang)}#bench">{s["ai_l"]} {ICON["arrow"]}</a>
    </section>

{cta_band(lang)}"""
