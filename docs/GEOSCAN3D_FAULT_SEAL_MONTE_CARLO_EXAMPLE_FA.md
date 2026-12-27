# مثال عددی آموزشی Monte Carlo برای Fault Seal
**وضعیت:** مثال کاملاً فرضی و قابل بازتولید؛ نه داده میدان، نه کالیبراسیون و نه خروجی نرم‌افزار GeoScan3D  
**تاریخ:** ۲۷ دسامبر ۲۰۲۶ | **شاخه:** `GeoScan-Development`

## 1. هدف مرحله
نشان‌دادن انتشار عدم‌قطعیت از GR و هندسه به SGR، و به‌صورت مستقل از فشار ورود موئینه به حاشیه فشار شناوری. هدف آموزش ساخت realization سازگار و خواندن توزیع خروجی است؛ هدف تولید احتمال واقعی آب‌بندی نیست.

## 2. اهمیت در زنجیره Fault Seal
SGR از Vshale، ضخامت لایه و throw مشتق می‌شود؛ بنابراین نمونه‌گیری مستقل SGR در کنار نمونه‌گیری همین ورودی‌ها، عدم‌قطعیت را دوباره‌شماری می‌کند (Yielding et al., 1997; Yielding et al., 2020). در مقابل، مقایسه (P_e) با (P_b) یک آزمون موئینه‌ای جداست. بدون رابطه کالیبره‌شده و شواهد سنگ گسل، این دو خروجی را نباید به یک امتیاز یا احتمال seal تبدیل کرد.

## 3. داده‌ها و منشأ
تمام اعداد این مثال ساخته‌شده و صرفاً آموزشی‌اند:
- سه بازه در پنجره چینه‌ای: ضخامت‌های ۸، ۷ و ۵ متر؛ GR ثابت به‌ترتیب ۳۲، ۵۸ و ۸۲ API.
- برای هر realization، (GR_{clean}sim U(18,26)) API و (GR_{shale}sim U(95,120)) API؛ مقدار اول همواره از دوم کمتر است.
- (throwsim U(20,30)) متر. سه بازه فوق در پنجره لغزش منظور شده‌اند؛ باقی پنجره در این مثال ساده، سهم شیل صفر دارد.
- فشار ورود فرضی (P_e) لگ‌نرمال با میانه ۰٫۴۲ MPa و انحراف معیار هندسی ۱٫۲۵.
- اختلاف چگالی سیال‌ها (Deltahosim U(250,350)) kg/m³ و ارتفاع ستون قائم (hsim U(100,200)) متر.
- تعداد تکرار (N=20{,}000)، seed برابر ۲۰۲۶۱۲۲۷ و مولد NumPy از نوع `default_rng`.

## 4. روش و فرض‌ها
### 4-1. حفظ وابستگی ورودی‌های GR و throw
برای سه متغیر throw، GRclean و GRshale از Gaussian copula استفاده شده است؛ انتخاب ساختار وابستگی باید مستند و با داده یا سناریوی قابل دفاع توجیه شود (IEAGHG, 2021). ماتریس هم‌بستگی متغیرهای نرمال نهفته به ترتیب ([throw,GRclean,GRshale]) چنین تعریف شد:

[
R=egin{bmatrix}
1&0.25&0.10\
0.25&1&0.55\
0.10&0.55&1
end{bmatrix}
]

این ماتریس یک فرض آموزشی است، نه هم‌بستگی اندازه‌گیری‌شده. پس از تبدیل نرمال به یکنواخت و اعمال توزیع‌های حاشیه‌ای، هم‌بستگی Pearson نمونه‌ای به‌ترتیب تقریباً ۰٫۲۲۵ بین throw و GRclean، ۰٫۰۹۳ بین throw و GRshale و ۰٫۵۳۰ بین دو endpoint گر ثبت شد. هم‌بستگی خروجی نمونه‌ای ممکن است با ماتریس نهفته یکسان نباشد.

### 4-2. محاسبه Vshale و SGR در هر realization
برای هر یک از سه بازه:

[
I_{GR,i}=rac{GR_i-GR_{clean}}{GR_{shale}-GR_{clean}},qquad
V_{sh,i}=min(1,max(0,I_{GR,i}))
]

در این مثال فقط روش خطی به‌کار رفته است؛ انتخاب روش تبدیل و endpoints در مطالعه واقعی باید با لیتولوژی، محیط چاه و مغزه/آزمون مستقل کنترل شود.

[
SGR(%)=100,rac{sum_i V_{sh,i}Delta z_i}{throw}
]

در هر realization، Vshale از endpoints همان realization محاسبه و سپس SGR از Vshale، ضخامت‌ها و throw مشتق شده است؛ SGR جداگانه نمونه‌گیری نمی‌شود. این فرمول همان تعریف پنجره لغزش است و پنجره واقعی باید با چینه‌شناسی و هندسه محلی گسل تعیین شود.

### 4-3. محاسبه مستقل حاشیه فشار
[
P_b=rac{Deltaho,g,h}{10^6}quad(MPa),qquad M=P_e-P_b
]

معیار صرفاً موئینه‌ای این مثال (M>0) است. فرض استقلال (P_e) از (Deltaho) و (h) فقط برای ساده‌سازی مثال اتخاذ شده و در کاربرد واقعی باید شرایط فشار، دما، سیال، ترشوندگی و منشأ داده آزمایشگاهی بررسی شود. این معیار هیچ رابطه‌ای با SGR در این مثال ندارد.

### 4-4. کد بازتولیدپذیر
کد زیر همان seed، توزیع‌ها، وابستگی‌ها و محاسبات گزارش‌شده را اجرا می‌کند:

```python
import numpy as np
from scipy.stats import norm, spearmanr

seed, N = 20261227, 20000
rng = np.random.default_rng(seed)
R = np.array([[1,.25,.10],[.25,1,.55],[.10,.55,1.]])
L = np.linalg.cholesky(R)
z = rng.standard_normal((N,3)) @ L.T
u = norm.cdf(z)

throw = 20 + 10*u[:,0]
gr_clean = 18 + 8*u[:,1]
gr_shale = 95 + 25*u[:,2]
gr_log = np.array([32.,58.,82.])
dz = np.array([8.,7.,5.])

igr = (gr_log[None,:]-gr_clean[:,None]) / (
    gr_shale[:,None]-gr_clean[:,None])
vsh = np.clip(igr, 0, 1)
sgr = 100*np.sum(vsh*dz[None,:], axis=1)/throw

pe = np.exp(np.log(.42)+np.log(1.25)*
            rng.standard_normal(N))
drho = 250 + 100*rng.random(N)
h = 100 + 100*rng.random(N)
pb = drho*9.80665*h/1e6
margin = pe-pb

for name, x in [("SGR",sgr),("Pe",pe),("Pb",pb),("M",margin)]:
    print(name, np.quantile(x,[.1,.5,.9],method="linear"))
print("capillary criterion frequency:", np.mean(margin>0))
for name, x in [("throw",throw),("GRclean",gr_clean),
                ("GRshale",gr_shale)]:
    print("SGR Spearman", name, spearmanr(x,sgr).statistic)
for name, x in [("Pe",pe),("delta_rho",drho),("h",h)]:
    print("M Spearman", name, spearmanr(x,margin).statistic)
```

## 5. کنترل کیفیت
- ترتیب endpoints در تمام realizationها حفظ شد: (GR_{clean}<GR_{shale}).
- Vshale در بازه صفر تا یک محدود شد.
- SGR از صفر تا ۱۰۰ درصد محدود ماند؛ در این مثال دامنه محاسبه‌شده حدود ۱۹٫۶۵ تا ۴۶٫۱۱ درصد است.
- seed، N، توزیع‌ها، ترتیب متغیرها در ماتریس وابستگی و روش صدک‌ها ثبت شده‌اند.
- صدک‌ها با روش خطی NumPy (`method="linear"`) محاسبه شده‌اند.
- وابستگی‌های بین ورودی‌ها صریح‌اند؛ فرض‌های استقلال برای بخش فشار جداگانه اعلام شده‌اند.

## 6. خروجی عددی مثال
<small>اعداد زیر خروجی اجرای واقعی کد با seed و N اعلام‌شده‌اند؛ گرد شده‌اند.</small>

| خروجی | P10 | P50 | P90 |
|---|---:|---:|---:|
| SGR (%) | ۲۳٫۴۳ | ۲۹٫۶۸ | ۳۷٫۹۳ |
| (P_e) (MPa) | ۰٫۳۱۵ | ۰٫۴۲۰ | ۰٫۵۶۰ |
| (P_b) (MPa) | ۰٫۳۱۷ | ۰٫۴۳۶ | ۰٫۵۷۳ |
| (M=P_e-P_b) (MPa) | −۰٫۱۸۴ | −۰٫۰۱۲ | ۰٫۱۶۲ |

میانگین SGR برابر ۳۰٫۲۲ درصد و انحراف معیار نمونه‌ای آن ۵٫۴۰ واحد درصد است. فراوانی realizationهایی که فقط معیار موئینه‌ای (P_e>P_b) را برآورده کردند ۴۶٫۳۵٪ است. **این عدد احتمال واقعی seal، احتمال موفقیت میدان یا حتی احتمال seal گسل نیست**؛ صرفاً فراوانی عبور از یک معیار فرضی در مدل فرضی است.

## 7. تفسیر و محدودیت
- در این نمونه، throw با SGR هم‌بستگی رتبه‌ای منفی دارد (Spearman حدود −۰٫۷۵۷)؛ GRclean و GRshale نیز به‌ترتیب حدود −۰٫۶۵۶ و −۰٫۶۷۱ هستند. این اعداد حساسیت جهانی یا سهم علّی مستقل نیستند؛ ورودی‌ها وابسته‌اند و SGR یک تابع مشتق‌شده از آن‌هاست.
- برای حاشیه فشار (M)، هم‌بستگی رتبه‌ای با (P_e) حدود +۰٫۶۷۱، با (Deltaho) حدود −۰٫۳۱۳ و با (h) حدود −۰٫۶۲۴ است.
- SGR ترکیب تخمینی gouge را نمایندگی می‌کند، نه پیوستگی واقعی smear، تراوایی یا فشار ورود. هیچ آستانه جهانی از این مثال استنتاج نمی‌شود.
- هم‌بستگی Spearman برای screening توصیفی مناسب است، اما در حضور وابستگی ورودی‌ها نباید به‌عنوان اثر مستقل یا حساسیت علّی تفسیر شود. برای تحلیل حساسیت دقیق‌تر باید روش وابستگی‌پذیر یا سناریوهای شرطی/مدل جانشین مناسب انتخاب شود.
- توزیع‌های یکنواخت و لگ‌نرمال، ماتریس هم‌بستگی و مقادیر ورودی‌ها فرضی‌اند. Monte Carlo کیفیت داده یا درستی مدل را تضمین نمی‌کند.
- تحلیل حساسیت وابستگی‌پذیر در سند [تحلیل حساسیت وابستگی‌پذیر و Shapley](GEOSCAN3D_FAULT_SEAL_SENSITIVITY_DEPENDENT_FA.md) انجام شده است؛ realizationهای هندسی دارای cut-off واقعی و کالیبراسیون (P_e) و رابطه SGR–AFPD هنوز انجام نشده‌اند؛ نمودارهای FS08/FS09 و آزمون پایداری N/seed در بخش ۱۰ تکمیل شده‌اند.

## 8. عدم‌قطعیت و سطح شواهد
**سطح شواهد: مثال محاسباتی بازتولیدپذیر با ورودی فرضی.** محاسبات عددی با Python اجرا شده‌اند؛ داده زمین‌شناسی واقعی، آزمایش مغزه، مدل هندسی سه‌بعدی یا کالیبراسیون محلی در کار نیست. فراوانی ۴۶٫۳۵٪ فقط خروجی معیار فرضی (P_e>P_b) است.

## 9. ارتباط با مرحله بعد
گام بعدی: تولید histogram و CDF واقعی از همین realizationها، بررسی همگرایی P10/P50/P90 در Nهای افزایشی و چند seed، سپس طراحی تحلیل حساسیت مناسب برای ورودی‌های وابسته. هم‌زمان شکل‌های FS06 و FS07 باید با XML parser و renderer کنترل شوند. تا قبل از دریافت داده واقعی و کالیبراسیون، هیچ خروجی به‌عنوان احتمال seal/leak گزارش نشود.

## منابع و مراجع

### الف) منابع فارسی
- موسوی، مهدی؛ فرهادی، علی؛ آذربخت، علیرضا؛ و زعفرانی، حمید. (۱۳۹۵). مطالعه تأثیر لحاظ عدم‌قطعیت‌های عمق رخدادها در نتایج تحلیل خطر لرزه‌ای احتمالاتی. *مجله مهندسی عمران شریف*، سال ۳۲، شماره ۲، صص. ۱۱۱–۱۱۸. [رکورد مقاله](https://www.magiran.com/paper/1603512). **دامنه استناد:** مثال کاربرد عمومی مونت‌کارلو در تحلیل عدم‌قطعیت؛ نه Fault Seal.
- شفیعی، مجتبی؛ قهرمان، بیژن؛ و ثقفیان، بهرام. (۱۳۹۸). مروری بر مفاهیم مدل‌سازی هیدرولوژی: بخش دوم، مبانی تحلیل عدم‌قطعیت. *آب و توسعه پایدار*، سال ۶، شماره ۱ (پیاپی ۱۲)، صص. ۳۵–۴۰. [رکورد مقاله](https://www.magiran.com/paper/2056560). **دامنه استناد:** مفاهیم عمومی عدم‌قطعیت و واسنجی؛ نه کالیبراسیون زمین‌شناسی گسل.

### ب) منابع لاتین
- IEAGHG. (2021). *Towards Improved Guidelines for Cost Evaluation of Carbon Capture and Storage*. https://ieaghg.org/publications/2021-TR05%20White%20Paper%20Towards%20improved%20guidelines%20for%20cost%20evaluation%20of%20carbon%20capture%20and%20storage.pdf
- Yielding, G., Freeman, B., & Needham, D. T. (1997). Quantitative fault seal prediction. *AAPG Bulletin*. https://nuwiki.aapg.org/Shale_gouge_ratio
- Yielding, G., et al. (2020). Integrated Fault Seal Analysis: An Introduction. Geological Society of London. https://pubs.geoscienceworld.org/gsl/books/edited-volume/2287/chapter-standard/127760025/Integrated-Fault-Seal-Analysis-An-Introduction
- Quantifying fault interpretation uncertainties and their impact on fault seal and seismic hazard analysis. (2024). *Journal of Structural Geology*. https://doi.org/10.1016/j.jsg.2024.105158
- Uncertainty in fault seal parameters: implications for CO₂ column height retention and storage capacity in geological CO₂ storage projects. (2019). *Solid Earth, 10*, 951–??? https://se.copernicus.org/articles/10/951/2019/se-10-951-2019.html. **مشخصات صفحات/نویسندگان نیازمند تکمیل از صفحه مقاله است.**

## منابع روش‌شناختی
- Yielding, G., Freeman, B. & Needham, D.T. (1997), *Quantitative fault seal prediction*, AAPG Bulletin — تعریف SGR به‌صورت سهم شیل در پنجره لغزش: https://nuwiki.aapg.org/Shale_gouge_ratio
- *Uncertainty in fault seal parameters: implications for CO₂ column height retention and storage capacity in geological CO₂ storage projects* (2019), Solid Earth — رابطه SGR و محدودیت الگوریتم در نمایش پیچیدگی واقعی سنگ گسل: https://se.copernicus.org/articles/10/951/2019/se-10-951-2019.html
- *Quantifying fault interpretation uncertainties and their impact on fault seal and seismic hazard analysis* (2024), Journal of Structural Geology — اثر عدم‌قطعیت هندسه و پارامترهای مشتق‌شده: https://doi.org/10.1016/j.jsg.2024.105158
- IEAGHG (2021), *Towards improved guidelines for cost evaluation of carbon capture and storage* — توضیح ساختار وابستگی/copula و هشدار درباره توزیع‌های ورودی نامطمئن: https://ieaghg.org/publications/2021-TR05%20White%20Paper%20Towards%20improved%20guidelines%20for%20cost%20evaluation%20of%20carbon%20capture%20and%20storage.pdf


## 10. نمودارهای توزیع و آزمون پایداری عددی
دو نمودار از همان ۲۰٬۰۰۰ realization و همان seed تولید و به مخزن افزوده شدند:
- [FS08 — هیستوگرام SGR](figures/FS08_SGR_histogram.svg): هیستوگرام ۳۲ بازه‌ای با چگالی نرمال‌شده.
- [FS09 — CDF تجربی SGR](figures/FS09_SGR_empirical_CDF.svg): تابع توزیع تجمعی تجربی بر اساس مقادیر مرتب‌شده.

### بررسی همگرایی با پیشوندهای نمونه ثابت
با استفاده از پیشوندهای همان توالی تصادفی seed=20261227:

| N | SGR P10 | SGR P50 | SGR P90 | فراوانی (P_e>P_b) |
|---:|---:|---:|---:|---:|
| ۱٬۰۰۰ | ۲۳٫۵۱۴ | ۲۹٫۷۵۳ | ۳۸٫۰۸۱ | ۰٫۴۷۲۰ |
| ۲٬۵۰۰ | ۲۳٫۶۵۸ | ۲۹٫۵۹۷ | ۳۸٫۱۳۷ | ۰٫۴۵۴۸ |
| ۵٬۰۰۰ | ۲۳٫۵۸۸ | ۲۹٫۶۹۲ | ۳۸٫۱۵۶ | ۰٫۴۵۵۴ |
| ۱۰٬۰۰۰ | ۲۳٫۵۱۴ | ۲۹٫۷۰۱ | ۳۸٫۰۳۵ | ۰٫۴۵۷۲ |
| ۲۰٬۰۰۰ | ۲۳٫۴۳۳ | ۲۹٫۶۷۶ | ۳۷٫۹۳۴ | ۰٫۴۶۳۵ |

### تکرار با seedهای مستقل
برای N=20,000 و seedهای ۲۰۲۶۱۲۲۷ تا ۲۰۲۶۱۲۳۱، بازه مقادیر P10 بین ۲۳٫۳۶۹ تا ۲۳٫۴۳۳، P50 بین ۲۹٫۶۶۲ تا ۲۹٫۷۱۱ و P90 بین ۳۷٫۸۱۷ تا ۳۷٫۹۹۷ درصد بود. فراوانی معیار مستقل (P_e>P_b) بین ۰٫۴۵۹۱ و ۰٫۴۶۵۹ تغییر کرد. این تکرارها نشان می‌دهند اعداد این مثال در این دامنه N/seed نسبتاً پایدارند؛ اما پایداری عددی، اعتبار زمین‌شناختی ورودی‌های فرضی یا احتمال seal را اثبات نمی‌کند.

**QA نمودارها:** فایل‌های SVG محلی با XML parser اعتبارسنجی و با CairoSVG به PNG رندر شدند. این آزمون برای FS08/FS09 انجام شده است؛ وضعیت FS06/FS07 و سایر SVGهای قدیمی جداگانه باید بررسی شود.


## 11. پیوند به تحلیل حساسیت وابستگی‌پذیر
تحلیل حساسیت با Shapley effects و نمونه‌گیری شرطی در Gaussian copula در سند [تحلیل حساسیت وابستگی‌پذیر و Shapley](GEOSCAN3D_FAULT_SEAL_SENSITIVITY_DEPENDENT_FA.md) آمده است. سهم‌های تقریبی واریانس SGR: throw=48.34%، GRclean=22.42% و GRshale=29.24%؛ این اعداد فقط برای مدل فرضی و توزیع مشترک مفروض‌اند.
