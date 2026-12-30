import json,re,os,subprocess
from playwright.sync_api import sync_playwright
URL="https://shop.stuttgarterbaeder.de/de/bookings/block_list/referer/user/?page=1&items_per_page=20&sort_field=first_start_datetime&sort_order=asc&tab=29"

def main():
    courses=json.load(open("courses.json",encoding="utf-8"))
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True)
        page=browser.new_page(locale="de-DE")
        page.goto(URL,wait_until="domcontentloaded",timeout=45000)
        page.wait_for_timeout(2500)
        text=page.locator("body").inner_text()
        # Each course starts with its course name and weekday; avoid mixing neighboring courses.
        chunks=re.split(r"(?=Babyschwimmen Stadtbad Heslach\s+(?:Mittwoch|Freitag)\s*\|)",text)
        for course in courses:
            if not course.get("enabled",True):continue
            ident=str(course["id"])
            matches=[c for c in chunks if re.search(r"\bID\s*"+re.escape(ident)+r"\b",c)]
            if len(matches)!=1:
                print(ident,"nicht eindeutig gefunden; kein Alarm");continue
            chunk=matches[0]
            m=re.search(r"Freie Plätze\s*(\d+)",chunk)
            if not m:
                print(ident,"keine verlässliche Platzzahl");continue
            count=int(m.group(1));print(ident,"freie Plätze:",count)
            # A count alone does not mean booking has opened.
            if count>0 and re.search(r"\bBuchen\b",chunk):
                title="Kurs möglicherweise buchbar: "+ident
                found=subprocess.run(["gh","issue","list","--state","open","--json","title"],capture_output=True,text=True,check=True)
                if title not in [i["title"] for i in json.loads(found.stdout)]:
                    subprocess.run(["gh","issue","create","--title",title,"--body",f"{course['name']}: {count} freie Plätze und Buchen-Text sichtbar. Bitte manuell prüfen: {URL}"],check=True)
        browser.close()
if __name__=="__main__":main()
