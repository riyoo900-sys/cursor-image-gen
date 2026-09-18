#!/usr/bin/env python3
"""Generate Arabic PDF comparing official vs independent digital-product prices."""

from pathlib import Path

from weasyprint import HTML

OUT_DIR = Path(__file__).resolve().parent
PDF_PATH = OUT_DIR / "digital-products-price-comparison-us-2026.pdf"

HTML_DOC = r"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<title>مقارنة أسعار المنتجات الرقمية — أمريكا 2026</title>
<style>
  @page {
    size: A4 landscape;
    margin: 12mm 12mm 16mm 12mm;
    @bottom-center {
      content: "مقارنة أسعار المنتجات الرقمية | أمريكا | سبتمبر 2026 | صفحة " counter(page);
      font-family: "Noto Naskh Arabic", "Noto Sans Arabic", sans-serif;
      font-size: 9pt;
      color: #5b6570;
    }
  }
  * { box-sizing: border-box; }
  body {
    font-family: "Noto Naskh Arabic", "Noto Sans Arabic", sans-serif;
    color: #1c2430;
    font-size: 10.5pt;
    line-height: 1.55;
    direction: rtl;
  }
  h1 {
    font-size: 22pt;
    margin: 0 0 6px;
    color: #0f2744;
  }
  h2 {
    font-size: 14.5pt;
    color: #fff;
    background: #0f2744;
    padding: 8px 12px;
    margin: 18px 0 8px;
    border-radius: 6px;
  }
  h3 {
    font-size: 12pt;
    color: #1a4f8b;
    margin: 14px 0 6px;
  }
  .kicker {
    color: #1a4f8b;
    font-weight: 700;
    margin-bottom: 4px;
  }
  .sub {
    color: #4a5560;
    margin: 0 0 12px;
  }
  .note, .warn {
    border-radius: 8px;
    padding: 10px 12px;
    margin: 8px 0 12px;
  }
  .note { background: #eef5fb; border: 1px solid #c5d8ee; }
  .warn { background: #fff6e8; border: 1px solid #f0d7a8; }
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 0 0 10px;
    font-size: 9.2pt;
  }
  thead { display: table-header-group; }
  tr { page-break-inside: avoid; break-inside: avoid; }
  th, td {
    border: 1px solid #d5dde6;
    padding: 6px 7px;
    vertical-align: top;
    text-align: right;
  }
  th {
    background: #14375c;
    color: #fff;
    font-weight: 700;
  }
  tr:nth-child(even) td { background: #f6f8fb; }
  .price-off { font-weight: 700; color: #0f2744; white-space: nowrap; }
  .price-ind { font-weight: 700; color: #8a4b12; }
  .tag {
    display: inline-block;
    background: #e8eef6;
    color: #14375c;
    border-radius: 10px;
    padding: 1px 8px;
    font-size: 8.5pt;
  }
  ul { margin: 6px 0 10px; padding-right: 18px; }
  li { margin: 3px 0; }
  .grid {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 10px;
    margin: 10px 0 4px;
  }
  .card {
    border: 1px solid #d5dde6;
    border-radius: 8px;
    padding: 10px 12px;
    background: #fff;
  }
  .card strong { display: block; color: #0f2744; margin-bottom: 4px; }
  .footer-note { font-size: 8.8pt; color: #5b6570; }
</style>
</head>
<body>

<p class="kicker">تقرير أسعار سوق أمريكا — سبتمبر 2026</p>
<h1>المنتجات الرقمية: شراء مرة واحدة مقابل الاشتراك</h1>
<p class="sub">
  مقارنة السعر عند الشركة الأم مع الأسعار الظاهرة عند البائعين المستقلين
  (Etsy ومتاجر مفاتيح رقمية مشابهة). العملة: دولار أمريكي قبل الضريبة.
</p>

<div class="grid">
  <div class="card">
    <strong>1) شراء مرة واحدة</strong>
    تدفع مرة، والرخصة تبقى للنسخة المشتراة بدون تجديد شهري أو سنوي.
  </div>
  <div class="card">
    <strong>2) اشتراك شهري</strong>
    يُخصم كل شهر. أعلى تكلفة على المدى الطويل، وأسهل إلغاء.
  </div>
  <div class="card">
    <strong>3) اشتراك سنوي</strong>
    تدفع سنة أو تلتزم سنة مع فاتورة شهرية. أرخص من الشهري المرن.
  </div>
</div>

<div class="note">
  <strong>كيف تقرأ عمود المستقلين:</strong>
  الأرقام نطاق إعلانات مشاهَدة على Etsy ومتاجر مستقلة (سبتمبر 2026)، وليست سعر موزّع معتمد.
  الإعلانات تظهر وتُحذف، والسعر يتغيّر يومياً. «لا يُباع رسمياً» تعني أن الشركة الأم لا تطرح هذا المنتج للمستهلك بهذه الصيغة.
</div>

<h2>أولاً — منتجات تُدفع مرة واحدة (ليست اشتراكاً)</h2>
<table>
  <thead>
    <tr>
      <th style="width:18%">المنتج</th>
      <th style="width:12%">الشركة الأم</th>
      <th style="width:16%">السعر الرسمي</th>
      <th style="width:22%">البائعون المستقلون / Etsy</th>
      <th>ملاحظة الترخيص</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Windows 11 Pro</td>
      <td>Microsoft</td>
      <td class="price-off">199.99$</td>
      <td class="price-ind">Etsy: 6–16$<br>متاجر مفاتيح: 8–30$</td>
      <td>رخصة دائمة لـ Windows 11 على جهاز واحد. ليست اشتراك. ليست وعداً بكل إصدارات ويندوز القادمة.</td>
    </tr>
    <tr>
      <td>ترقية Windows 11 Home → Pro</td>
      <td>Microsoft</td>
      <td class="price-off">حوالي 99$</td>
      <td class="price-ind">غالباً يُباع كمفتاح Pro كامل 6–16$</td>
      <td>رخصة رقمية مربوطة بالحساب والجهاز. النقل لجهاز آخر أصعب من رخصة Retail الكاملة.</td>
    </tr>
    <tr>
      <td>Windows 11 Home</td>
      <td>Microsoft</td>
      <td class="price-off">حوالي 139$</td>
      <td class="price-ind">5–15$</td>
      <td>شراء مرة واحدة. نسخة منزلية بدون أدوات Pro للشركات.</td>
    </tr>
    <tr>
      <td>Office Home 2024</td>
      <td>Microsoft</td>
      <td class="price-off">149.99$</td>
      <td class="price-ind">قليل الظهور باسم 2024<br>البديل الشائع: Office 2021 Pro Plus بـ 20–40$</td>
      <td>دفعة واحدة لجهاز واحد. Word + Excel + PowerPoint + OneNote. استخدام غير تجاري.</td>
    </tr>
    <tr>
      <td>Office Home &amp; Business 2024</td>
      <td>Microsoft</td>
      <td class="price-off">249.99$</td>
      <td class="price-ind">25–50$ غالباً باسم Pro Plus</td>
      <td>دفعة واحدة + Outlook + استخدام تجاري. جهاز واحد. بدون OneDrive 1TB وبدون تحديثات الميزات.</td>
    </tr>
    <tr>
      <td>Office 2021 Professional Plus</td>
      <td>Microsoft</td>
      <td class="price-off">غير معروض للمستهلك<br>رخصة شركات فقط</td>
      <td class="price-ind">Etsy/متاجر: 20–40$</td>
      <td>أكثر صيغة ظاهرة عند المستقلين. ليست منتج Microsoft Store المنزلي.</td>
    </tr>
    <tr>
      <td>Adobe Photoshop / Illustrator / Premiere «مدى الحياة»</td>
      <td>Adobe</td>
      <td class="price-off">غير موجود رسمياً</td>
      <td class="price-ind">30–50$ لكل تطبيق</td>
      <td>Adobe تبيع اشتراكاً فقط للإصدارات الحالية. عروض lifetime ليست من متجر Adobe.</td>
    </tr>
    <tr>
      <td>Adobe Acrobat Pro «مدى الحياة»</td>
      <td>Adobe</td>
      <td class="price-off">غير موجود رسمياً</td>
      <td class="price-ind">25–50$</td>
      <td>الرسمي اشتراك سنوي/شهري فقط.</td>
    </tr>
    <tr>
      <td>AutoCAD رخصة دائمة</td>
      <td>Autodesk</td>
      <td class="price-off">متوقف منذ سنوات</td>
      <td class="price-ind">50–300$ أو «سنة» رخيصة</td>
      <td>Autodesk تبيع اشتراكاً فقط. لا رخصة مدى الحياة جديدة من الشركة.</td>
    </tr>
    <tr>
      <td>CorelDRAW Graphics Suite (خيار دائم في بعض القنوات)</td>
      <td>Alludo / Corel</td>
      <td class="price-off">غالباً 249–499$ حسب العرض</td>
      <td class="price-ind">40–120$</td>
      <td>من الشركات القليلة التي ما زالت تعرض أحياناً شراء مرة واحدة بجانب الاشتراك.</td>
    </tr>
  </tbody>
</table>
<p class="footer-note">الخلاصة: المنتج الرسمي الوحيد «مرة واحدة» بطلب أمريكي ضخم هو ويندوز وOffice 2024. Adobe وAutodesk الحاليان ليسا شراء مرة واحدة.</p>

<h2>ثانياً — اشتراكات شهرية (السعر عند الدفع كل شهر)</h2>
<table>
  <thead>
    <tr>
      <th style="width:18%">المنتج</th>
      <th style="width:12%">الشركة الأم</th>
      <th style="width:16%">السعر الرسمي الشهري</th>
      <th style="width:22%">البائعون المستقلون / Etsy</th>
      <th>ملاحظة</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Microsoft 365 Personal</td>
      <td>Microsoft</td>
      <td class="price-off">9.99$ / شهر</td>
      <td class="price-ind">نادراً شهري<br>يُباع عادة كمفتاح سنة 30–50$</td>
      <td>شخص واحد + 1TB. الإلغاء يحوّل التطبيقات للقراءة فقط.</td>
    </tr>
    <tr>
      <td>Microsoft 365 Family</td>
      <td>Microsoft</td>
      <td class="price-off">12.99$ / شهر</td>
      <td class="price-ind">سنة: 50–80$</td>
      <td>حتى 6 أشخاص. أفضل قيمة أسرية رسمياً.</td>
    </tr>
    <tr>
      <td>Adobe Photoshop</td>
      <td>Adobe</td>
      <td class="price-off">22.99$ / شهر<br>(التزام سنوي)<br>أعلى بدون التزام</td>
      <td class="price-ind">حساب/شهر: 8–20$<br>أو lifetime 30–50$</td>
      <td>لا يوجد Photoshop رسمي بلا اشتراك للإصدار الحالي.</td>
    </tr>
    <tr>
      <td>Adobe Photography<br>(Photoshop + Lightroom)</td>
      <td>Adobe</td>
      <td class="price-off">19.99$ / شهر</td>
      <td class="price-ind">20–45$ «سنة أو مدى الحياة»</td>
      <td>أرخص من Photoshop وحده رسمياً.</td>
    </tr>
    <tr>
      <td>Adobe Acrobat Pro</td>
      <td>Adobe</td>
      <td class="price-off">19.99$ / شهر<br>أو 29.99$ بدون التزام سنوي</td>
      <td class="price-ind">25–50$</td>
      <td>PDF للشركات.</td>
    </tr>
    <tr>
      <td>Adobe Creative Cloud Standard</td>
      <td>Adobe</td>
      <td class="price-off">54.99$ / شهر<br>(التزام سنوي)</td>
      <td class="price-ind">يُخلط مع حزمة الكل بـ 80–150$/سنة</td>
      <td>معظم التطبيقات المكتبية.</td>
    </tr>
    <tr>
      <td>Adobe Creative Cloud Pro</td>
      <td>Adobe</td>
      <td class="price-off">69.99$ / شهر (سنوي)<br>104.99$ / شهر مرن</td>
      <td class="price-ind">80–150$ لسنة كاملة</td>
      <td>كل التطبيقات + مزايا AI. أعلى طلب إبداعي.</td>
    </tr>
    <tr>
      <td>Canva Pro</td>
      <td>Canva</td>
      <td class="price-off">حوالي 15$ / شهر</td>
      <td class="price-ind">5–10$ / شهر أو 20–40$ / سنة</td>
      <td>طلب ضخم عند غير المصممين المحترفين.</td>
    </tr>
    <tr>
      <td>ChatGPT Plus</td>
      <td>OpenAI</td>
      <td class="price-off">20$ / شهر</td>
      <td class="price-ind">6–13$ / شهر</td>
      <td>OpenAI لا تبيع اشتراك سنوي رسمي للأفراد بهذا الاسم.</td>
    </tr>
    <tr>
      <td>Claude Pro</td>
      <td>Anthropic</td>
      <td class="price-off">20$ / شهر</td>
      <td class="price-ind">8–15$ / شهر</td>
      <td>ذكاء اصطناعي للكتابة والتحليل.</td>
    </tr>
    <tr>
      <td>Microsoft Copilot Pro</td>
      <td>Microsoft</td>
      <td class="price-off">حوالي 20$ / شهر</td>
      <td class="price-ind">ظهور ضعيف كمفتاح مستقل</td>
      <td>مربوط بحساب Microsoft.</td>
    </tr>
    <tr>
      <td>Google AI / Gemini Advanced<br>(ضمن Google One)</td>
      <td>Google</td>
      <td class="price-off">حوالي 20$ / شهر</td>
      <td class="price-ind">8–15$ / شهر</td>
      <td>غالباً دعوة لحساب وليس مفتاح تقليدي.</td>
    </tr>
    <tr>
      <td>Figma Professional</td>
      <td>Figma / Adobe</td>
      <td class="price-off">16–25$ / محرر / شهر</td>
      <td class="price-ind">10–20$ / شهر</td>
      <td>تصميم واجهات. يُفوتر على المقاعد.</td>
    </tr>
    <tr>
      <td>Zoom Workplace Pro</td>
      <td>Zoom</td>
      <td class="price-off">حوالي 16$ / شهر</td>
      <td class="price-ind">ظهور محدود</td>
      <td>اجتماعات. البيع الرسمي عبر Zoom أو شركاء.</td>
    </tr>
    <tr>
      <td>Grammarly Premium / Pro</td>
      <td>Grammarly</td>
      <td class="price-off">حوالي 12–30$ / شهر حسب الخطة</td>
      <td class="price-ind">8–15$ / شهر أو 20–40$ / سنة</td>
      <td>تصحيح إنجليزي. طلب كتابي أمريكي عالٍ.</td>
    </tr>
    <tr>
      <td>NordVPN (فاتورة شهر بشهر)</td>
      <td>Nord Security</td>
      <td class="price-off">حوالي 12–15$ / شهر</td>
      <td class="price-ind">يُباع كباقات 6–24 شهراً بـ 15–40$</td>
      <td>السعر الرسمي الأرخص عند الالتزام سنتين من الموقع الأم.</td>
    </tr>
    <tr>
      <td>Netflix</td>
      <td>Netflix</td>
      <td class="price-off">حوالي 7–25$ حسب الخطة</td>
      <td class="price-ind">مشاركة حساب 4–8$</td>
      <td>اشتراك حساب، ليس مفتاح تثبيت.</td>
    </tr>
    <tr>
      <td>Spotify Premium</td>
      <td>Spotify</td>
      <td class="price-off">حوالي 11.99$ / شهر<br>Individual</td>
      <td class="price-ind">3–8$ / شهر</td>
      <td>الموقع الأم لديه أيضاً Duo/Family بسعر أعلى.</td>
    </tr>
    <tr>
      <td>YouTube Premium</td>
      <td>Google</td>
      <td class="price-off">حوالي 13.99$ / شهر</td>
      <td class="price-ind">4–8$ / شهر</td>
      <td>يشمل غالباً YouTube Music.</td>
    </tr>
    <tr>
      <td>AutoCAD</td>
      <td>Autodesk</td>
      <td class="price-off">260$ / شهر</td>
      <td class="price-ind">نادراً شهري<br>سنة رخيصة 50–300$</td>
      <td>الشهري الرسمي أغلى بكثير من السنوي.</td>
    </tr>
  </tbody>
</table>

<h2>ثالثاً — اشتراكات سنوية (السعر لسنة كاملة من الشركة الأم)</h2>
<table>
  <thead>
    <tr>
      <th style="width:18%">المنتج</th>
      <th style="width:12%">الشركة الأم</th>
      <th style="width:16%">السعر الرسمي للسنة</th>
      <th style="width:22%">البائعون المستقلون / Etsy</th>
      <th>يعادل شهرياً رسمياً</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Microsoft 365 Personal</td>
      <td>Microsoft</td>
      <td class="price-off">99.99$</td>
      <td class="price-ind">30–50$</td>
      <td>8.33$ إذا قُسمت السنة</td>
    </tr>
    <tr>
      <td>Microsoft 365 Family</td>
      <td>Microsoft</td>
      <td class="price-off">129.99$</td>
      <td class="price-ind">50–80$</td>
      <td>10.83$</td>
    </tr>
    <tr>
      <td>Microsoft 365 Premium</td>
      <td>Microsoft</td>
      <td class="price-off">حوالي 199.99$</td>
      <td class="price-ind">ظهور ضعيف</td>
      <td>حوالي 16.67$</td>
    </tr>
    <tr>
      <td>Adobe Photoshop</td>
      <td>Adobe</td>
      <td class="price-off">حوالي 276$<br>(22.99 × 12)</td>
      <td class="price-ind">30–50$ (غالباً كمدى حياة)</td>
      <td>22.99$</td>
    </tr>
    <tr>
      <td>Adobe Photography Plan</td>
      <td>Adobe</td>
      <td class="price-off">حوالي 240$<br>(19.99 × 12)</td>
      <td class="price-ind">30–50$</td>
      <td>19.99$</td>
    </tr>
    <tr>
      <td>Adobe Acrobat Pro</td>
      <td>Adobe</td>
      <td class="price-off">239.88$ سنوي مسبق<br>أو 19.99 × 12</td>
      <td class="price-ind">25–50$</td>
      <td>19.99$</td>
    </tr>
    <tr>
      <td>Adobe Illustrator / Premiere / InDesign / After Effects</td>
      <td>Adobe</td>
      <td class="price-off">حوالي 276$ لكل تطبيق</td>
      <td class="price-ind">30–50$ لكل تطبيق</td>
      <td>22.99$</td>
    </tr>
    <tr>
      <td>Adobe Creative Cloud Standard</td>
      <td>Adobe</td>
      <td class="price-off">حوالي 660$<br>(54.99 × 12)</td>
      <td class="price-ind">80–150$ لحزمة «كل التطبيقات سنة»</td>
      <td>54.99$</td>
    </tr>
    <tr>
      <td>Adobe Creative Cloud Pro</td>
      <td>Adobe</td>
      <td class="price-off">حوالي 840$ (شهري سنوي)<br>حوالي 780$ إذا دُفعت السنة مقدماً</td>
      <td class="price-ind">Softifix وأشباهه: حوالي 130$<br>نطاق عام: 80–150$</td>
      <td>65–70$</td>
    </tr>
    <tr>
      <td>Canva Pro</td>
      <td>Canva</td>
      <td class="price-off">120$</td>
      <td class="price-ind">20–40$</td>
      <td>10$ عند الدفع السنوي الرسمي</td>
    </tr>
    <tr>
      <td>AutoCAD</td>
      <td>Autodesk</td>
      <td class="price-off">2,095$</td>
      <td class="price-ind">50–300$</td>
      <td>حوالي 175$ إذا قُسم السنوي الرسمي</td>
    </tr>
    <tr>
      <td>Autodesk Revit / Inventor</td>
      <td>Autodesk</td>
      <td class="price-off">آلاف الدولارات / سنة</td>
      <td class="price-ind">90–400$</td>
      <td>اشتراك فقط من Autodesk</td>
    </tr>
    <tr>
      <td>Norton 360 Deluxe</td>
      <td>Gen Digital</td>
      <td class="price-off">غالباً 50–120$ بعد العروض<br>التجديد أعلى</td>
      <td class="price-ind">15–40$</td>
      <td>الأمن من أعلى المنتجات الدورية في أمريكا</td>
    </tr>
    <tr>
      <td>Bitdefender Total Security</td>
      <td>Bitdefender</td>
      <td class="price-off">حوالي 40–80$</td>
      <td class="price-ind">15–35$</td>
      <td>سنة لعدة أجهزة حسب الخطة</td>
    </tr>
    <tr>
      <td>McAfee Plus</td>
      <td>McAfee</td>
      <td class="price-off">حوالي 50–110$</td>
      <td class="price-ind">15–40$</td>
      <td>يُباع كثيراً مع الأجهزة الجديدة</td>
    </tr>
    <tr>
      <td>Malwarebytes Premium</td>
      <td>Malwarebytes</td>
      <td class="price-off">حوالي 40–80$</td>
      <td class="price-ind">15–30$</td>
      <td>طبقة حماية إضافية</td>
    </tr>
    <tr>
      <td>NordVPN (أفضل عرض رسمي عادة سنتان)</td>
      <td>Nord Security</td>
      <td class="price-off">حوالي 42–90$ بما يعادل السنة<br>حسب العرض 1–2 سنة</td>
      <td class="price-ind">15–40$ / سنة</td>
      <td>الموقع الأم أرخص بكثير عند السنتين لا الشهر الواحد</td>
    </tr>
    <tr>
      <td>ExpressVPN</td>
      <td>Kape / Express</td>
      <td class="price-off">أعلى من Nord عادة 80–130$ / سنة</td>
      <td class="price-ind">20–50$</td>
      <td>طلب بحث قوي رغم السعر</td>
    </tr>
    <tr>
      <td>ChatGPT Plus</td>
      <td>OpenAI</td>
      <td class="price-off">240$ إذا دُفع 20$ × 12<br>لا خطة سنوية رسمية للأفراد</td>
      <td class="price-ind">عروض «سنة» 50–80$ أو شهر 6–13$</td>
      <td>المستقلون يبيعون سنة، الشركة الأم شهر بشهر</td>
    </tr>
    <tr>
      <td>Xbox Game Pass Ultimate</td>
      <td>Microsoft</td>
      <td class="price-off">حوالي 20$ / شهر<br>بطاقات 1–3 أشهر شائعة</td>
      <td class="price-ind">بطاقات أرخص 10–30% أحياناً</td>
      <td>يُفضَّل كبطاقات رسمية لا مفاتيح رمادية</td>
    </tr>
    <tr>
      <td>PlayStation Plus Extra/Premium</td>
      <td>Sony</td>
      <td class="price-off">حوالي 80–160$ / سنة حسب المستوى</td>
      <td class="price-ind">خصم 10–40% على البطاقات</td>
      <td>بطاقات رقمية ذات طلب كبير</td>
    </tr>
  </tbody>
</table>

<h2>رابعاً — ملخص سريع لنفس المنتج بثلاث صيغ</h2>
<table>
  <thead>
    <tr>
      <th>المنتج</th>
      <th>مرة واحدة رسمي</th>
      <th>شهري رسمي</th>
      <th>سنوي رسمي</th>
      <th>المستقلون / Etsy</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Windows 11 Pro</td>
      <td class="price-off">199.99$</td>
      <td>لا يوجد</td>
      <td>لا يوجد</td>
      <td class="price-ind">6–16$ على Etsy</td>
    </tr>
    <tr>
      <td>Microsoft Office / 365</td>
      <td class="price-off">150$ Home 2024<br>250$ Home &amp; Business</td>
      <td class="price-off">9.99–12.99$</td>
      <td class="price-off">99.99–129.99$</td>
      <td class="price-ind">مفتاح دائم 20–40$ أو سنة 30–80$</td>
    </tr>
    <tr>
      <td>Adobe Photoshop</td>
      <td>لا يوجد</td>
      <td class="price-off">22.99$</td>
      <td class="price-off">~276$</td>
      <td class="price-ind">30–50$ مدى حياة شائع</td>
    </tr>
    <tr>
      <td>Adobe كل التطبيقات</td>
      <td>لا يوجد</td>
      <td class="price-off">55–70$ (التزام)<br>حتى 105$ مرن</td>
      <td class="price-off">660–840$</td>
      <td class="price-ind">~130$ لسنة</td>
    </tr>
    <tr>
      <td>AutoCAD</td>
      <td>متوقف</td>
      <td class="price-off">260$</td>
      <td class="price-off">2,095$</td>
      <td class="price-ind">50–300$</td>
    </tr>
    <tr>
      <td>Canva Pro</td>
      <td>لا يوجد</td>
      <td class="price-off">~15$</td>
      <td class="price-off">120$</td>
      <td class="price-ind">20–40$ / سنة</td>
    </tr>
    <tr>
      <td>ChatGPT Plus</td>
      <td>لا يوجد</td>
      <td class="price-off">20$</td>
      <td>لا خطة رسمية (240$ إذا حسبتها)</td>
      <td class="price-ind">6–13$ / شهر</td>
    </tr>
  </tbody>
</table>

<div class="warn">
  <strong>مصادر الأرقام:</strong>
  الأسعار الرسمية من قوائم Microsoft وAdobe وAutodesk وCanva وOpenAI في السوق الأمريكي (سبتمبر 2026)، قبل الضريبة، وقد تختلف حسب الدولة والعروض.
  أسعار المستقلين نطاق إعلانات على Etsy ومتاجر مفاتيح رقمية مشابهة في نفس الفترة، وليست عرضاً ثابتاً ولا تأكيداً أن البائع موزّع معتمد من الشركة الأم.
  Etsy تعتبر الملف الرقمي من صنع البائع؛ مفاتيح ويندوز/أوفيس/أدوبي تظهر ثم تُحذف. للمقارنة التجارية فقط.
</div>

<p class="footer-note">
  ملف مرجعي داخلي — لا يغني عن التحقق من صفحة الشركة الأم وقت الشراء بالجملة.
  برامج الشركاء للبحث: Microsoft Partner/CSP ، Adobe VIP ، Autodesk Partner ، Canva Partners ، Gen Digital/Norton resellers.
</p>

</body>
</html>
"""


def main() -> None:
    HTML(string=HTML_DOC, base_url=str(OUT_DIR)).write_pdf(PDF_PATH)
    print(f"Wrote {PDF_PATH} ({PDF_PATH.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
