#!/usr/bin/env python3
"""Generate Arabic PDF: top 50 US digital products, prices, billing type, legal status."""

from html import escape
from pathlib import Path

from weasyprint import HTML

OUT_DIR = Path(__file__).resolve().parent
PDF_PATH = OUT_DIR / "digital-products-price-comparison-us-2026.pdf"

# Legal labels for independent resale vs authorized channels.
L_PARTNER = ("شريك", "قانوني فقط عبر شريك/موزّع معتمد من الشركة الأم. البيع كمفتاح على Etsy بدون تفويض: غير قانوني.")
L_KEYS = ("غير قانوني", "بيع مفاتيح أو حسابات كبائع مستقل (Etsy وأشباهه) غير مصرّح من الناشر.")
L_ACCOUNT = ("غير قانوني", "إعادة بيع اشتراك/مشاركة حساب تخالف شروط الشركة وغالباً غير قانونية.")
L_CARD = ("قانوني بشروط", "بطاقة هدية أصلية من موزّع بطاقات معتمد: قانوني. مشاركة الحساب أو أكواد مسروقة: غير قانوني.")
L_OWN = ("قانوني", "قانوني إذا كان الملف من صنعك. استخدام علامات/قوالب الشركات بدون ترخيص: غير قانوني.")

PRODUCTS = [
    # rank, name, company, pay, official, independent, legal_tuple
    (1, "Microsoft 365 Personal", "Microsoft", "شهري + سنوي", "9.99$/شهر أو 99.99$/سنة", "سنة: 30–50$", L_PARTNER),
    (2, "Microsoft 365 Family", "Microsoft", "شهري + سنوي", "12.99$/شهر أو 129.99$/سنة", "سنة: 50–80$", L_PARTNER),
    (3, "Microsoft 365 Business Standard", "Microsoft", "شهري + سنوي", "حوالي 12.50$/مستخدم/شهر", "أقل ظهور من الخطط المنزلية", L_PARTNER),
    (4, "Microsoft 365 Business Premium", "Microsoft", "شهري + سنوي", "حوالي 22$/مستخدم/شهر", "ظهور محدود", L_PARTNER),
    (5, "Office Home 2024", "Microsoft", "مرة واحدة", "149.99$", "قليل باسم 2024؛ البديل الشائع Pro Plus 20–40$", L_PARTNER),
    (6, "Office Home & Business 2024", "Microsoft", "مرة واحدة", "249.99$", "25–50$ غالباً باسم Pro Plus", L_PARTNER),
    (7, "Office 2021 Professional Plus", "Microsoft", "مرة واحدة (شركات)", "غير معروض للمستهلك في المتجر الأم", "Etsy/متاجر: 20–40$", L_KEYS),
    (8, "Windows 11 Pro", "Microsoft", "مرة واحدة", "199.99$", "Etsy: 6–16$ | متاجر مفاتيح: 8–30$", L_KEYS),
    (9, "Windows 11 Home", "Microsoft", "مرة واحدة", "حوالي 139$", "5–15$", L_KEYS),
    (10, "ترقية Windows 11 Home → Pro", "Microsoft", "مرة واحدة", "حوالي 99$ من Store", "يُباع كمفتاح Pro كامل 6–16$", L_KEYS),
    (11, "Google Workspace Business Standard", "Google", "شهري + سنوي", "حوالي 14.40$/مستخدم/شهر", "ظهور ضعيف كمفتاح", L_PARTNER),
    (12, "Google One (2TB)", "Google", "شهري + سنوي", "حوالي 10$/شهر", "حساب/دعوة: 5–8$/شهر", L_ACCOUNT),
    (13, "Adobe Creative Cloud Pro", "Adobe", "شهري + سنوي", "69.99$/شهر (سنوي) أو ~780–840$/سنة", "سنة: 80–150$ (Softifix ~130$)", L_PARTNER),
    (14, "Adobe Creative Cloud Standard", "Adobe", "شهري + سنوي", "54.99$/شهر ≈ 660$/سنة", "يُخلط مع حزمة الكل 80–150$/سنة", L_PARTNER),
    (15, "Adobe Photoshop", "Adobe", "شهري + سنوي (لا مدى حياة رسمي)", "22.99$/شهر ≈ 276$/سنة", "30–50$ «مدى حياة» أو حساب 8–20$/شهر", L_KEYS),
    (16, "Adobe Photography Plan", "Adobe", "شهري + سنوي", "19.99$/شهر ≈ 240$/سنة", "20–45$", L_PARTNER),
    (17, "Adobe Illustrator", "Adobe", "شهري + سنوي", "22.99$/شهر ≈ 276$/سنة", "30–50$", L_KEYS),
    (18, "Adobe Premiere Pro", "Adobe", "شهري + سنوي", "22.99$/شهر ≈ 276$/سنة", "30–50$", L_KEYS),
    (19, "Adobe Acrobat Pro", "Adobe", "شهري + سنوي", "19.99$/شهر أو 239.88$/سنة", "25–50$", L_KEYS),
    (20, "Adobe InDesign", "Adobe", "شهري + سنوي", "22.99$/شهر ≈ 276$/سنة", "30–50$", L_KEYS),
    (21, "Adobe After Effects", "Adobe", "شهري + سنوي", "22.99$/شهر ≈ 276$/سنة", "30–50$", L_KEYS),
    (22, "Canva Pro", "Canva", "شهري + سنوي", "حوالي 15$/شهر أو 120$/سنة", "5–10$/شهر أو 20–40$/سنة", L_ACCOUNT),
    (23, "Canva for Teams", "Canva", "شهري + سنوي", "أعلى من Pro / مقعد", "20–50$/سنة عروض مستقلة", L_ACCOUNT),
    (24, "Figma Professional", "Figma / Adobe", "شهري + سنوي", "16–25$/محرر/شهر", "10–20$/شهر", L_ACCOUNT),
    (25, "AutoCAD", "Autodesk", "شهري + سنوي (لا دائم رسمي)", "260$/شهر أو 2,095$/سنة", "50–300$", L_KEYS),
    (26, "Autodesk Revit", "Autodesk", "سنوي", "آلاف الدولارات/سنة", "90–400$", L_KEYS),
    (27, "Autodesk Inventor", "Autodesk", "سنوي", "آلاف الدولارات/سنة", "90–400$", L_KEYS),
    (28, "CorelDRAW Graphics Suite", "Alludo / Corel", "مرة واحدة أو اشتراك", "غالباً 249–499$ أو اشتراك سنوي", "40–120$", L_PARTNER),
    (29, "ChatGPT Plus", "OpenAI", "شهري فقط رسمياً", "20$/شهر (240$ إذا حسبت السنة)", "6–13$/شهر أو «سنة» 50–80$", L_ACCOUNT),
    (30, "ChatGPT Team / Business", "OpenAI", "شهري + سنوي", "أعلى من Plus حسب المقاعد", "حسابات مشتركة بأسعار أقل", L_ACCOUNT),
    (31, "Microsoft Copilot Pro", "Microsoft", "شهري", "حوالي 20$/شهر", "ظهور ضعيف كمفتاح", L_PARTNER),
    (32, "Google AI / Gemini Advanced", "Google", "شهري", "حوالي 20$/شهر (ضمن Google One)", "8–15$/شهر", L_ACCOUNT),
    (33, "Claude Pro", "Anthropic", "شهري", "20$/شهر", "8–15$/شهر", L_ACCOUNT),
    (34, "Midjourney", "Midjourney", "شهري", "حوالي 10–60$/شهر", "حسابات مخفّضة 8–25$", L_ACCOUNT),
    (35, "Norton 360 Deluxe", "Gen Digital", "سنوي (+ عروض)", "غالباً 50–120$ ثم تجديد أعلى", "15–40$", L_PARTNER),
    (36, "Bitdefender Total Security", "Bitdefender", "سنوي", "حوالي 40–80$", "15–35$", L_PARTNER),
    (37, "McAfee Plus", "McAfee", "سنوي", "حوالي 50–110$", "15–40$", L_PARTNER),
    (38, "Malwarebytes Premium", "Malwarebytes", "سنوي", "حوالي 40–80$", "15–30$", L_PARTNER),
    (39, "NordVPN", "Nord Security", "شهري أو 1–2 سنة", "شهر: ~12–15$ | أفضل عرض رسمي يعادل 42–90$/سنة", "15–40$/سنة", L_ACCOUNT),
    (40, "ExpressVPN", "Kape / Express", "شهري + سنوي", "غالباً 80–130$/سنة", "20–50$", L_ACCOUNT),
    (41, "1Password", "AgileBits", "شهري + سنوي", "حوالي 3–8$/مستخدم/شهر", "ظهور محدود", L_PARTNER),
    (42, "Zoom Workplace Pro", "Zoom", "شهري + سنوي", "حوالي 16$/شهر", "ظهور محدود", L_PARTNER),
    (43, "Grammarly Premium / Pro", "Grammarly", "شهري + سنوي", "حوالي 12–30$/شهر أو ~144$/سنة", "8–15$/شهر أو 20–40$/سنة", L_ACCOUNT),
    (44, "Dropbox Plus / Professional", "Dropbox", "شهري + سنوي", "حوالي 12–20$/شهر", "ظهور محدود", L_PARTNER),
    (45, "Notion Plus / Business", "Notion", "شهري + سنوي", "حوالي 10–18$/مستخدم/شهر", "قوالب Notion: قانوني إذا من صنعك / حساب Plus: غير قانوني", L_OWN),
    (46, "Netflix", "Netflix", "شهري", "حوالي 7–25$ حسب الخطة", "مشاركة حساب 4–8$", L_ACCOUNT),
    (47, "Spotify Premium", "Spotify", "شهري + Family", "حوالي 11.99$/شهر Individual", "3–8$/شهر", L_ACCOUNT),
    (48, "YouTube Premium", "Google", "شهري + عائلي", "حوالي 13.99$/شهر", "4–8$/شهر", L_ACCOUNT),
    (49, "Xbox Game Pass Ultimate / PlayStation Plus", "Microsoft / Sony", "شهري + بطاقات أشهر/سنة", "Game Pass ~20$/شهر | PS Plus ~80–160$/سنة", "بطاقات أرخص 10–40% أحياناً", L_CARD),
    (50, "Roblox / Steam / Apple Gift Cards", "Roblox / Valve / Apple", "بطاقة رصيد (مرة واحدة للقيمة)", "القيمة الاسمية 10–100$+", "غالباً قرب القيمة أو خصم بسيط", L_CARD),
]


def legal_cell(kind: str, detail: str) -> str:
    cls = {
        "شريك": "badge-partner",
        "غير قانوني": "badge-no",
        "قانوني بشروط": "badge-yes",
        "قانوني": "badge-yes",
    }[kind]
    return (
        f'<span class="badge {cls}">{escape(kind)}</span>'
        f'<div class="legal-detail">{escape(detail)}</div>'
    )


def rows_html() -> str:
    parts = []
    for rank, name, company, pay, official, independent, legal in PRODUCTS:
        kind, detail = legal
        parts.append(
            "<tr>"
            f"<td class='c'>{rank}</td>"
            f"<td><strong>{escape(name)}</strong></td>"
            f"<td>{escape(company)}</td>"
            f"<td>{escape(pay)}</td>"
            f"<td class='price-off'>{escape(official)}</td>"
            f"<td class='price-ind'>{escape(independent)}</td>"
            f"<td>{legal_cell(kind, detail)}</td>"
            "</tr>"
        )
    return "\n".join(parts)


HTML_DOC = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<title>أفضل 50 منتجاً رقمياً في أمريكا — أسعار ووضع قانوني</title>
<style>
  @page {{
    size: A4 landscape;
    margin: 11mm 10mm 15mm 10mm;
    @bottom-center {{
      content: "أفضل 50 منتجاً رقمياً | أمريكا | سبتمبر 2026 | صفحة " counter(page);
      font-family: "Noto Naskh Arabic", "Noto Sans Arabic", sans-serif;
      font-size: 8.5pt;
      color: #5b6570;
    }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: "Noto Naskh Arabic", "Noto Sans Arabic", sans-serif;
    color: #1c2430;
    font-size: 10pt;
    line-height: 1.5;
    direction: rtl;
  }}
  h1 {{ font-size: 20pt; margin: 0 0 6px; color: #0f2744; }}
  h2 {{
    font-size: 13.5pt; color: #fff; background: #0f2744;
    padding: 7px 12px; margin: 14px 0 8px; border-radius: 6px;
  }}
  .kicker {{ color: #1a4f8b; font-weight: 700; margin-bottom: 4px; }}
  .sub {{ color: #4a5560; margin: 0 0 10px; }}
  .grid {{
    display: grid; grid-template-columns: 1fr 1fr 1fr 1fr;
    gap: 8px; margin: 8px 0 12px;
  }}
  .card {{
    border: 1px solid #d5dde6; border-radius: 8px;
    padding: 8px 10px; background: #fff; font-size: 9pt;
  }}
  .card strong {{ display: block; margin-bottom: 3px; color: #0f2744; }}
  .note, .warn {{
    border-radius: 8px; padding: 8px 11px; margin: 6px 0 10px; font-size: 9.2pt;
  }}
  .note {{ background: #eef5fb; border: 1px solid #c5d8ee; }}
  .warn {{ background: #fff6e8; border: 1px solid #f0d7a8; }}
  table {{
    width: 100%; border-collapse: collapse; margin: 0 0 8px; font-size: 8.1pt;
  }}
  thead {{ display: table-header-group; }}
  tr {{ page-break-inside: avoid; break-inside: avoid; }}
  th, td {{
    border: 1px solid #d5dde6; padding: 5px 6px;
    vertical-align: top; text-align: right;
  }}
  th {{ background: #14375c; color: #fff; font-weight: 700; }}
  tr:nth-child(even) td {{ background: #f6f8fb; }}
  .c {{ text-align: center; font-weight: 700; color: #14375c; width: 28px; }}
  .price-off {{ font-weight: 700; color: #0f2744; }}
  .price-ind {{ font-weight: 700; color: #8a4b12; }}
  .badge {{
    display: inline-block; border-radius: 10px;
    padding: 1px 8px; font-size: 8pt; font-weight: 700; color: #fff;
  }}
  .badge-no {{ background: #b42318; }}
  .badge-partner {{ background: #b54708; }}
  .badge-yes {{ background: #027a48; }}
  .legal-detail {{ margin-top: 3px; font-weight: 400; color: #333; font-size: 7.7pt; line-height: 1.4; }}
  .footer-note {{ font-size: 8.5pt; color: #5b6570; }}
</style>
</head>
<body>

<p class="kicker">تقرير سوق أمريكا — سبتمبر 2026 — 50 منتجاً</p>
<h1>أفضل 50 منتجاً رقمياً: الأسعار + نوع الدفع + الوضع القانوني</h1>
<p class="sub">
  الطلب حسب حجم الشراء والبحث في أمريكا. الأسعار بالدولار قبل الضريبة.
  عمود المستقلين = إعلانات Etsy ومتاجر مفاتيح مشابهة (نطاق، يتغيّر يومياً).
</p>

<div class="grid">
  <div class="card"><strong>مرة واحدة</strong>ويندوز، Office 2024، بطاقات رصيد. تدفع مرة بلا تجديد شهري.</div>
  <div class="card"><strong>اشتراك شهري</strong>Adobe، ChatGPT، نتفليكس، سبوتيفاي. أعلى تكلفة إن دفعت شهراً بشهر.</div>
  <div class="card"><strong>اشتراك سنوي</strong>Microsoft 365، Canva Pro، AutoCAD، Norton. أرخص من الشهري المرن.</div>
  <div class="card"><strong>الوضع القانوني</strong>أخضر = مسموح بشروط. برتقالي = شريك معتمد فقط. أحمر = بيع مستقل غير قانوني.</div>
</div>

<div class="note">
  <strong>كيف يُقرأ عمود «البيع القانوني»:</strong>
  الحكم هنا على <u>إعادة بيعك أنت للمنتج كبائع مستقل</u> (متجرك أو Etsy)، وليس على شراء المستهلك من الشركة الأم.
  الشراء من Microsoft/Adobe لمستخدمه النهائي قانوني. إعادة بيع مفاتيح أو حسابات بدون عقد موزّع: غير قانونية في الغالب.
</div>

<h2>الجدول الكامل — أفضل 50</h2>
<table>
  <thead>
    <tr>
      <th>#</th>
      <th>المنتج</th>
      <th>الشركة الأم</th>
      <th>نوع الدفع</th>
      <th>السعر الرسمي</th>
      <th>Etsy / المستقلون</th>
      <th>البيع القانوني</th>
    </tr>
  </thead>
  <tbody>
    {rows_html()}
  </tbody>
</table>

<h2>ملخص قانوني سريع</h2>
<table>
  <thead>
    <tr>
      <th>النوع</th>
      <th>أمثلة من القائمة</th>
      <th>هل البيع المستقل قانوني؟</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>مفاتيح ويندوز / أوفيس رخيصة</td>
      <td>Windows 11 Pro، Office 2021 Pro Plus</td>
      <td><span class="badge badge-no">غير قانوني</span><div class="legal-detail">ليست قناة Microsoft للمستهلك. المفاتيح الرخيصة غالباً OEM/Volume يُمنع إعادة بيعها.</div></td>
    </tr>
    <tr>
      <td>اشتراكات Adobe / Autodesk / Microsoft 365</td>
      <td>Photoshop، CC Pro، AutoCAD، 365</td>
      <td><span class="badge badge-partner">شريك فقط</span><div class="legal-detail">قانوني عبر Adobe VIP / Microsoft CSP / Autodesk Partner. غير قانوني كمفتاح Etsy.</div></td>
    </tr>
    <tr>
      <td>حسابات اشتراك مشاركة</td>
      <td>ChatGPT، Canva، Netflix، Spotify، VPN</td>
      <td><span class="badge badge-no">غير قانوني</span><div class="legal-detail">مخالف لشروط الخدمة، وقد يُغلق الحساب ويعلق Stripe/PayPal.</div></td>
    </tr>
    <tr>
      <td>بطاقات رقمية أصلية</td>
      <td>Roblox، Steam، Apple، Xbox/PS بطاقات</td>
      <td><span class="badge badge-yes">قانوني بشروط</span><div class="legal-detail">إذا اشتريت البطاقة من موزّع معتمد وبعت الرمز الأصلي. مشاركة الحساب ليست بطاقة.</div></td>
    </tr>
    <tr>
      <td>ملفاتك أنت</td>
      <td>قوالب Notion/Canva من تصميمك، دورات، برامجك</td>
      <td><span class="badge badge-yes">قانوني</span><div class="legal-detail">هذا أكثر مسار آمن لمتجر رقمي على Etsy وStripe.</div></td>
    </tr>
  </tbody>
</table>

<div class="warn">
  <strong>مصادر الأرقام:</strong>
  الأسعار الرسمية من قوائم Microsoft وAdobe وAutodesk وCanva وOpenAI وGoogle في السوق الأمريكي (سبتمبر 2026).
  أسعار المستقلين نطاق إعلانات، وليست تأكيداً أن البائع موزّع معتمد.
  هذا التقرير مرجعي تجاري وليس استشارة قانونية. للبيع بالجملة تواصل مع برنامج الشركاء: Microsoft CSP، Adobe VIP، Autodesk Partner، موزعو بطاقات InComm/Blackhawk.
</div>

<p class="footer-note">50 منتجاً مرتبة تقريباً حسب قوة الطلب في أمريكا (إنتاجية، إبداع، أمن، ذكاء اصطناعي، ترفيه وبطاقات).</p>
</body>
</html>
"""


def main() -> None:
    assert len(PRODUCTS) == 50, len(PRODUCTS)
    HTML(string=HTML_DOC, base_url=str(OUT_DIR)).write_pdf(PDF_PATH)
    print(f"Wrote {PDF_PATH} ({PDF_PATH.stat().st_size} bytes, {len(PRODUCTS)} products)")


if __name__ == "__main__":
    main()
