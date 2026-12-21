"""Read signed USD millions from the first annual column of Apple's consolidated statements."""
import xml.etree.ElementTree as ET


def statement_detail(payload, period):
    detail = []
    year = period["year"]
    for table in ET.fromstring(payload).findall(".//{*}table"):
        text = "".join(table.itertext())
        if "Operating activities:" in text and "Financing activities:" in text:
            sheet = "Cash Flows"
        elif "Common stock issued" in text and "Beginning balances" in text:
            sheet = "Stockholders Equity"
        else:
            continue
        section = "Opening"
        for tr in table.findall(".//{*}tr"):
            cells = [" ".join("".join(td.itertext()).split()) for td in tr.findall("{*}td")]
            cells = [s for s in cells if s not in ("", "$", "%")]
            if not cells:
                continue
            label = cells[0]
            if label.startswith("September"):
                if not label.endswith(str(year)):
                    raise ValueError("Unexpected fiscal year")
                continue
            if label.endswith(":"):
                if not label.startswith(("Adjustments", "Changes in")):
                    section = label[:-1]
                continue
            if len(cells) < 2:
                continue
            raw = cells[1].replace(",", "").replace("(", "-").replace(")", "")
            value = 0 if raw == "\u2014" else int(raw)
            detail.append(dict(fiscal_year=year, sheet=sheet, section=section, label=label,
                               millions=value, accession=period["accn"]))
            if "ending balances" in label.lower() and label.startswith(("Total", "Cash,")):
                break
    return detail


def reconcile(detail, normalized):
    checks = []
    prior = {}
    for year in sorted({r["fiscal_year"] for r in normalized}):
        reported = {r["metric"]: r["value"]/1e6 for r in normalized if r["fiscal_year"] == year}
        def check(name, actual, expected):
            if actual != expected:
                raise ValueError(f"FY{year} {name}: {actual} vs {expected}")
            checks.append(dict(fiscal_year=year, check=name, passed=True, detail="USD residual 0"))

        def rows(sheet):
            return [(r["label"], r["millions"]) for r in detail
                    if r["fiscal_year"] == year and r["sheet"] == sheet]

        equity = rows("Stockholders Equity")
        cash = rows("Cash Flows")
        if not equity or not cash:
            raise ValueError("Missing consolidated statement")
        for key, data in [("equity", equity), ("cash_including_restricted", cash)]:
            if key in prior:
                check(key + "_opening", data[0][1], prior[key])
            check(key + "_closing", data[-1][1], reported[key])
            prior[key] = data[-1][1]
        starts = [i for i,(k,v) in enumerate(equity) if k.startswith("Beginning")]
        ends = [i for i,(k,v) in enumerate(equity) if k.startswith("Ending")]
        for metric, start, end in zip(("paid_in_capital","retained_earnings","accumulated_oci"), starts, ends, strict=True):
            check(metric + "_roll", sum(v for _,v in equity[start:end]), equity[end][1])
            check(metric + "_reported", equity[end][1], reported[metric])
        check("equity_roll", equity[0][1] + sum(v for i,(_,v) in enumerate(equity)
              if 0 < i < len(equity)-1 and i not in starts+ends), equity[-1][1])
        start = 1
        for kind in ("operating", "investing", "financing"):
            end = next(i for i,(k,v) in enumerate(cash) if k.startswith("Cash ") and kind+" activities" in k)
            check(kind+"_detail", sum(v for _,v in cash[start:end]), cash[end][1])
            check(kind+"_reported", cash[end][1], reported[kind+"_cash_flow"])
            start = end+1
        check("cash_roll", cash[0][1]+cash[-2][1], cash[-1][1])
    return checks
