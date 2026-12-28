# -*- coding: utf-8 -*-
"""
Yılbaşı ve Kültürel Hassasiyetler
Yalnızca Türkçe arayüz, doğrudan seçili modül görünümü, her modül kutucuğu ve penceresine ayrı renk.
"""

from typing import Callable, Dict, List, Sequence
import streamlit as st


# Sayfa Yapılandırması
st.set_page_config(
    page_title="Yılbaşı ve Kültürel Hassasiyetler",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Özel CSS Stilleri
st.markdown(
    """
    <style>
    [data-testid="stSidebar"], [data-testid="collapsedControl"] { display: none !important; }
    .block-container { padding-top: 1.2rem !important; }

    *, *::before, *::after {
        -webkit-user-select: none !important;
        -moz-user-select: none !important;
        -ms-user-select: none !important;
        user-select: none !important;
    }
    html { scroll-behavior: smooth; }
    .main { background-color: #f8fafc; }
    .stApp { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }

    /* Üstteki 6 modül butonunun her birine ayrı renk */
    [class*="st-key-yilbasi_modul_secim_btn_0"] button {
        background-color: #fef3c7 !important;
        color: #78350f !important;
        border: 2px solid #d97706 !important;
        font-weight: 700 !important;
    }
    [class*="st-key-yilbasi_modul_secim_btn_1"] button {
        background-color: #dcfce7 !important;
        color: #14532d !important;
        border: 2px solid #16a34a !important;
        font-weight: 700 !important;
    }
    [class*="st-key-yilbasi_modul_secim_btn_2"] button {
        background-color: #dbeafe !important;
        color: #1e3a8a !important;
        border: 2px solid #2563eb !important;
        font-weight: 700 !important;
    }
    [class*="st-key-yilbasi_modul_secim_btn_3"] button {
        background-color: #f3e8ff !important;
        color: #581c87 !important;
        border: 2px solid #9333ea !important;
        font-weight: 700 !important;
    }
    [class*="st-key-yilbasi_modul_secim_btn_4"] button {
        background-color: #ffe4e6 !important;
        color: #881337 !important;
        border: 2px solid #e11d48 !important;
        font-weight: 700 !important;
    }
    [class*="st-key-yilbasi_modul_secim_btn_5"] button {
        background-color: #ccfbf1 !important;
        color: #134e4a !important;
        border: 2px solid #0d9488 !important;
        font-weight: 700 !important;
    }

    /* Seçili (aktif) modül butonu vurgusu */
    div[data-testid="stButton"] button[kind="primary"] {
        box-shadow: 0 0 0 3px rgba(15, 23, 42, 0.28) !important;
        transform: translateY(-1px);
    }

    /* Her modül penceresi için farklı renk teması */
    .mod-panel-0 {
        background: linear-gradient(180deg, #fffbeb 0%, #fde68a 100%);
        border: 2px solid #d97706;
        border-top: 7px solid #b45309;
        border-radius: 12px;
        padding: 22px 24px;
        margin-bottom: 18px;
        box-shadow: 0 4px 14px rgba(217, 119, 6, 0.14);
    }
    .mod-panel-1 {
        background: linear-gradient(180deg, #f0fdf4 0%, #bbf7d0 100%);
        border: 2px solid #16a34a;
        border-top: 7px solid #15803d;
        border-radius: 12px;
        padding: 22px 24px;
        margin-bottom: 18px;
        box-shadow: 0 4px 14px rgba(22, 163, 74, 0.14);
    }
    .mod-panel-2 {
        background: linear-gradient(180deg, #eff6ff 0%, #bfdbfe 100%);
        border: 2px solid #2563eb;
        border-top: 7px solid #1d4ed8;
        border-radius: 12px;
        padding: 22px 24px;
        margin-bottom: 18px;
        box-shadow: 0 4px 14px rgba(37, 99, 235, 0.14);
    }
    .mod-panel-3 {
        background: linear-gradient(180deg, #faf5ff 0%, #e9d5ff 100%);
        border: 2px solid #9333ea;
        border-top: 7px solid #7e22ce;
        border-radius: 12px;
        padding: 22px 24px;
        margin-bottom: 18px;
        box-shadow: 0 4px 14px rgba(147, 51, 234, 0.14);
    }
    .mod-panel-4 {
        background: linear-gradient(180deg, #fff1f2 0%, #fecdd3 100%);
        border: 2px solid #e11d48;
        border-top: 7px solid #be123c;
        border-radius: 12px;
        padding: 22px 24px;
        margin-bottom: 18px;
        box-shadow: 0 4px 14px rgba(225, 29, 72, 0.14);
    }
    .mod-panel-5 {
        background: linear-gradient(180deg, #f0fdfa 0%, #99f6e4 100%);
        border: 2px solid #0d9488;
        border-top: 7px solid #0f766e;
        border-radius: 12px;
        padding: 22px 24px;
        margin-bottom: 18px;
        box-shadow: 0 4px 14px rgba(13, 148, 136, 0.14);
    }

    .panel-heading {
        font-size: 26px;
        font-weight: 800;
        color: #0f172a;
        margin: 0 0 8px 0;
        line-height: 1.25;
    }
    .panel-caption {
        font-size: 13.5px;
        color: #334155;
        margin: 0 0 16px 0;
    }

    .legal-box {
        background-color: #efeae1;
        border: 1px solid #dfd6c7;
        border-left: 5px solid #9a6b38;
        padding: 18px 22px;
        border-radius: 8px;
        font-size: 13.5px;
        color: #3a352f;
        margin-top: 24px;
        margin-bottom: 14px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        line-height: 1.65;
    }
    .legal-title {
        color: #7c5228;
        font-weight: 800;
        font-size: 15px;
        letter-spacing: 0.3px;
        margin-bottom: 10px;
    }
    .legal-box p { margin: 0 0 10px 0; }
    .legal-box p:last-child { margin-bottom: 0; }

    .neden-box {
        background-color: #ffffff;
        border-left: 5px solid #d97706;
        padding: 15px;
        border-radius: 6px;
        margin-bottom: 14px;
        line-height: 1.6;
        box-shadow: 0 1px 3px rgba(0,0,0,0.06);
    }
    .ayet-box {
        background-color: #ffffff;
        border-left: 5px solid #16a34a;
        padding: 15px;
        border-radius: 6px;
        margin-bottom: 14px;
        line-height: 1.6;
        box-shadow: 0 1px 3px rgba(0,0,0,0.06);
    }
    .hadis-box {
        background-color: #ffffff;
        border-left: 5px solid #2563eb;
        padding: 15px;
        border-radius: 6px;
        margin-bottom: 14px;
        line-height: 1.6;
        box-shadow: 0 1px 3px rgba(0,0,0,0.06);
    }
    .bediuzzaman-box {
        background-color: #ffffff;
        border-left: 5px solid #9333ea;
        padding: 15px;
        border-radius: 6px;
        margin-bottom: 14px;
        line-height: 1.6;
        box-shadow: 0 1px 3px rgba(0,0,0,0.06);
    }
    .akif-box {
        background-color: #ffffff;
        border-left: 5px solid #e11d48;
        padding: 15px;
        border-radius: 6px;
        margin-bottom: 14px;
        line-height: 1.6;
        box-shadow: 0 1px 3px rgba(0,0,0,0.06);
    }
    .alim-grid {
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 12px;
    }
    @media (max-width: 768px) {
        .alim-grid { grid-template-columns: 1fr; }
    }
    .veli-card {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 6px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.08);
        border-top: 4px solid #0d9488;
        line-height: 1.6;
    }
    </style>

    <script>
    document.addEventListener('contextmenu', function(e) { e.preventDefault(); });
    document.addEventListener('keydown', function(e) {
        var key = e.keyCode || e.which;
        var ctrlOrMeta = e.ctrlKey || e.metaKey;
        if (
            (ctrlOrMeta && (key === 67 || key === 86 || key === 85 || key === 65 || key === 83 || key === 80)) ||
            (ctrlOrMeta && e.shiftKey && (key === 73 || key === 74 || key === 67)) ||
            key === 123
        ) {
            e.preventDefault();
        }
    });
    </script>
    """,
    unsafe_allow_html=True,
)


def modul_secim_cubugu(
    bolumler: Sequence[Dict[str, str]],
    baslik: str = "Modüller",
    anahtar: str = "yilbasi_modul_secim",
) -> int:
    if not bolumler:
        return 0

    k_aktif = f"{anahtar}_aktif_idx"
    if k_aktif not in st.session_state:
        st.session_state[k_aktif] = 0

    with st.container(border=True):
        st.markdown(f"**{baslik}**")
        cols = st.columns(3)
        for idx, b in enumerate(bolumler):
            col = cols[idx % 3]
            secili = st.session_state[k_aktif] == idx
            with col:
                if st.button(
                    f"{'● ' if secili else ''}{b['ad']}",
                    key=f"{anahtar}_btn_{idx}",
                    type="primary" if secili else "secondary",
                    use_container_width=True,
                ):
                    st.session_state[k_aktif] = idx
                    st.rerun()

    st.divider()
    return int(st.session_state[k_aktif])


MENU_OPTIONS: List[str] = [
    "🛑 Neden Kutlanmamalı? (Gerekçeler)",
    "📖 Ayetler ve DİB Meali",
    "⚡ Hadis-i Şerifler ve Benzeşmeme",
    "📚 Bediüzzaman Hazretleri",
    "🖋️ Mehmet Akif Ersoy",
    "🌟 İslam Âlimlerinin Görüşleri",
]

BOLUM_META: List[Dict[str, str]] = [
    {"id": "bolum-1", "ad": MENU_OPTIONS[0]},
    {"id": "bolum-2", "ad": MENU_OPTIONS[1]},
    {"id": "bolum-3", "ad": MENU_OPTIONS[2]},
    {"id": "bolum-4", "ad": MENU_OPTIONS[3]},
    {"id": "bolum-5", "ad": MENU_OPTIONS[4]},
    {"id": "bolum-6", "ad": MENU_OPTIONS[5]},
]

LEGAL_WARNING = """
<div class="legal-title">⚖️ KAYNAKÇA, YAPAY ZEKÂ VE YASAL BİLGİLENDİRME</div>
<p>Bu platformda sunulan Kur'an-ı Kerim mealleri, açıklamalar ve hadis-i şerif rivayetleri konuyla ilişkili olarak yapay zekâ destekli sistemler tarafından derlenmiş, seçilmiş veya eşleştirilmiştir. Ayet meallerinde başta Diyanet İşleri Başkanlığı yayınları olmak üzere ilgili içeriklerin hemen altında belirtilen kaynaklardan alıntı yapılmakta ve yararlanılmaktadır. Hadis-i şerifler ve diğer rivayetlerde ise her bir metnin altında yer alan kaynak bilgisi esas alınmaktadır. Yapay zekâ tarafından yapılan eşleştirme, özetleme veya kaynak yönlendirmelerinde bağlam, tercüme, hadis numarası, sıhhat derecesi ya da atıf hataları oluşabilir. Metinlerin orijinal bağlamı, tefsir/şerh açıklamaları ve ilmî doğruluğu için her zaman ilgili temel eserlere ve yetkili dinî/resmî kaynaklara başvurulması tavsiye edilir.</p>
<p>Bu site yalnızca bilgilendirme, araştırma ve ön inceleme amaçlı bir derleme aracıdır; resmî fetva, ilmî hüküm veya bağlayıcı dinî tavsiye niteliği taşımaz. Bilgi paylaşımı amaçlıdır; ticareti yapılmaz. İzinsiz kopyalanamaz ve farklı bir amaçla kullanılamaz. İçeriklerin kullanımından veya olası yorum/eksikliklerden doğabilecek doğrudan ya da dolaylı hiçbir zarardan yazılım geliştirici sorumlu tutulamaz.</p>
"""

INFO_NOTE = (
    "💡 Bilgi Notu: Uygulama bulut sunucularda barındırıldığında uyku moduna geçebilir. "
    "'Yes, get this app back up!' butonuna tıklayarak tekrar aktifleştirebilirsiniz."
)


def mod_neden_kutlanmamali() -> None:
    html = """
    <div class="mod-panel-0">
        <div class="panel-heading">🛑 Miladi Yılbaşı ve Noel Kutlamaları Neden Yapılmamalıdır?</div>
        <div class="neden-box">
            <b>1. Akidevi Esaslar ve Kültürel Kökenler:</b><br>
            Miladi yılbaşı kutlamaları; Noel kültürü, çam süsleme, Noel baba figürü gibi Hristiyanlık ve eski geleneklerle ilişkilendirilen unsurları barındırır. Bu kutlamaların yapılmaması, Müslümanların kendi inanç ve ibadet/bayram esaslarını koruması ile ilgilidir.
        </div>
        <div class="neden-box">
            <b>2. Kültürel Kimlik ve Benzeşmeme İlkesi:</b><br>
            İslam, Müslümanların kendine has bir şahsiyet sahibi olmasını öğütler. "Kim bir kavme benzeşirse o ondandır" ilkesi gereği Müslümanların kendi dinî ve kültürel çizgilerini korumaları esastır.
        </div>
        <div class="neden-box">
            <b>3. İsraf, Kumar (Piyango) ve Alkol:</b><br>
            Yılbaşı geceleri piyango (kumar), alkol, israf ve ölçüsüz eğlencelerin yaygınlaşabildiği ortamlara zemin hazırlar; Müslümanların bu tür aşırılıklardan uzak durması gerekir.
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)


def mod_ayetler() -> None:
    ayetler_listesi = [
        (
            "Furkân Suresi, 72. Ayet",
            "“Onlar yalan yere şahitlik etmezler; boş ve anlamsız şeylerle karşılaştıklarında ise vakarla (oradan) geçip giderler.”",
            "Diyanet İşleri Başkanlığı Kur'an Yolu Meali",
        ),
        (
            "Câsiye Suresi, 18. Ayet",
            "“Sonra da seni din hususunda açık bir şeriat (yol) üzere kıldık; artık sen ona uy, bilmeyenlerin heveslerine uyma.”",
            "Diyanet İşleri Başkanlığı Kur'an Yolu Meali",
        ),
        (
            "Âl-i İmrân Suresi, 19. Ayet",
            "“Şüphesiz Allah katında din İslâm'dır...”",
            "Diyanet İşleri Başkanlığı Kur'an Yolu Meali",
        ),
        (
            "Bakara Suresi, 120. Ayet",
            "“Sen onların dinlerine uymadıkça ne Yahudiler ne de Hristiyanlar asla senden razı olmazlar...”",
            "Diyanet İşleri Başkanlığı Kur'an Yolu Meali",
        ),
        (
            "Mâide Suresi, 51. Ayet",
            "“Ey iman edenler! Yahudileri ve Hristiyanları dost (ve veli) edinmeyin. Onlar birbirlerinin dostudurlar. Sizden kim onları dost edinirse şüphesiz o da onlardandır...”",
            "Diyanet İşleri Başkanlığı Kur'an Yolu Meali",
        ),
    ]
    kartlar = "".join(
        f"""
        <div class="ayet-box">
            <b>📖 {baslik}:</b><br>
            {metin}<br>
            <small style="color: #047857;"><i>Kaynak: {kaynak}</i></small>
        </div>
        """
        for baslik, metin, kaynak in ayetler_listesi
    )
    st.markdown(
        f"""
        <div class="mod-panel-1">
            <div class="panel-heading">📖 Kur'an-ı Kerim'de Kültürel Benzeşmeme ve Hakikat Ölçüsü (DİB Meali)</div>
            {kartlar}
        </div>
        """,
        unsafe_allow_html=True,
    )


def mod_hadisler() -> None:
    hadisler_listesi = [
        (
            "1. Benzeşme İlkesi",
            "“Kim bir kavme benzeşirse, o ondandır.”",
            "Ebû Dâvûd, Libâs, 4 (Hadis no: 4031)",
        ),
        (
            "2. Önceki Milletlerin Yoluna Uyma",
            "“Andolsun ki siz, sizden önceki milletlerin yollarına karış karış, adım adım uyacaksınız. Hatta onlar bir keler deliğine girseler, siz de onların arkasından gireceksiniz.” Sahabeler sordu: “Ya Resulallah, bunlar Yahudi ve Hristiyanlar mı?” Peygamberimiz: “Ya kim olacak?” buyurdu.",
            "Buhârî, Enbiyâ, 50; İ'tisâm, 14; Müslim, İlim, 6",
        ),
        (
            "3. Sünnete Sarılma ve Bid'at",
            "“Sözlerin en hayırlısı Allah'ın kitabıdır. Yolların en hayırlısı Muhammed'in yoludur. İşlerin en kötüleri ise sonradan çıkarılan bid'atlardır. Her bid'at dalalettir.”",
            "Müslim, Cum'a, 43 (Hadis no: 867)",
        ),
        (
            "4. Ehl-i Kitaba Benzememe Hassasiyeti",
            "“Bizden başkasına benzeyen bizden değildir. Yahudi ve Hristiyanlara benzemeyin...”",
            "İlgili rivayetlerin benzeşmeme babındaki hadis şerhleri (kaynak teyidi önerilir)",
        ),
        (
            "5. Gaflet ve Özentinin Neticesi",
            "“Nefsim kudret elinde olan Allah'a yemin ederim ki, sizden öncekilerin âdetlerine uyarsınız.”",
            "İbn Mâce, Fiten, 17 (muhtasar/anlam rivayeti)",
        ),
    ]
    kartlar = "".join(
        f"""
        <div class="hadis-box">
            <b>⚡ {baslik}:</b><br>
            <i>{metin}</i><br>
            <b>Kaynak:</b> {kaynak}
        </div>
        """
        for baslik, metin, kaynak in hadisler_listesi
    )
    st.markdown(
        f"""
        <div class="mod-panel-2">
            <div class="panel-heading">⚡ Hadis-i Şeriflerde Başkalarına Benzeşmeme İlkesi</div>
            {kartlar}
        </div>
        """,
        unsafe_allow_html=True,
    )


def mod_bediuzzaman() -> None:
    bediuzzaman_20_ornek = [
        ("1. Sünnet-i Seniyye Yerine Batı Âdetleri", "Müslümanların kendi medeniyet değerlerinden uzaklaşıp sefih gelenekleri ve batıl âdetleri benimsemesinin ahlaki çöküntü getirdiğini ifade eder.", "Risale-i Nur Külliyatı, Lem'alar, On Birinci Lem'a"),
        ("2. Sefahatin Eğlence Adıyla Sunulması", "Yılbaşı eğlenceleri gibi kutlamaların, özellikle gençleri cezbeden sefahat ortamlarına dönüşebileceğine dikkat çeker.", "Risale-i Nur Külliyatı, Mektûbât, 29. Mektup"),
        ("3. İçtimai Hayatın Zayıflaması", "Bilim ve tekniğin faydalı yönleri alınırken, ahlakı zedeleyen alışkanlıkların taklit edilmesinin toplumsal yapıyı zayıflattığını vurgular.", "Risale-i Nur Külliyatı, Hutbe-i Şamiye"),
        ("4. Geçici Heveslere Kapılma", "Geçici ve sefih eğlencelere kapılanların, manevi huzur ve hakikat ölçülerinden uzaklaşabileceğini belirtir.", "Risale-i Nur Külliyatı, Sözler, 30. Söz"),
        ("5. Millî Şahsiyetin Muhafazası", "Bir toplumun öz kimliğini ve ahlaki değerlerini bırakıp başka milletlerin âdetlerine özenmesinin kimlik kaybına yol açtığını vurgular.", "Risale-i Nur Külliyatı, Mektûbât, Hakikat Çekirdekleri"),
        ("6. Batıl Âdetlerin Maskelenmiş Halleri", "Çeşitli geleneklerin modern eğlence kisvesi altında sunulmasının kültürel benzeşmeye zemin hazırladığını belirtir; Müslümanların kendi değerlerini gözetmesi gerektiğini ifade eder.", "Risale-i Nur Külliyatı, Kastamonu Lahikası"),
        ("7. Kumar ve Alkol Bataklığı", "Yılbaşı gecelerinde yaygınlaşan kumar, alkol ve israf gibi unsurların toplumsal ahlakı ve bereketi zedelediğini ifade eder.", "Risale-i Nur Külliyatı, Lem'alar, 14. Lem'a"),
        ("8. Hakiki Medeniyet ile Sefahat", "Hakiki medeniyetin ilim, sanat ve ahlaki kemal olduğunu; sefahat ve rezaletin ise medeniyet sayılamayacağını açıklar.", "Risale-i Nur Külliyatı, Barla Lahikası"),
        ("9. Gençliğin İfsat Edilmesi", "Sefih eğlencelerin ve batıl âdetlerin, genç nesilleri millî ve manevi değerlerinden koparma riski taşıdığını vurgular.", "Risale-i Nur Külliyatı, Emirdağ Lahikası"),
        ("10. Müslümanların Kendi Bayramları", "Müslümanların kendi dinî bayram ve manevi günleri varken, gayrimüslimlere mahsus yılbaşı ve Noel âdetlerine özenmenin isabetsizliğini vurgular.", "Risale-i Nur Külliyatı, Şualar"),
        ("11. Gaflet Uykusunda Ömrü Tüketmek", "Ömür sermayesinin geçerken gaflet, eğlence ve kumar içinde vakit harcamanın hayatın hikmetine aykırı olduğunu belirtir.", "Risale-i Nur Külliyatı, Mesnevî-i Nuriye"),
        ("12. Batı'nın Kötüsünü Almak", "Teknoloji ve ilim yerine ahlaki gevşekliklerin, sarhoşluk kültürünün ve yılbaşı âdetlerinin alınmasının zararlarını dile getirir.", "Risale-i Nur Külliyatı, İşârâtü'l-İ'câz"),
        ("13. Şahsiyetsizleştirme Süreci", "Başka toplumların âdetlerini taklit eden kişinin, kendi manevi şahsiyetini zayıflatıp köksüz bir hale düşebileceğini ifade eder.", "Risale-i Nur Külliyatı, Divan-ı Harb-i Örfî"),
        ("14. Manevi Direncin İçten Zayıflatılması", "Toplumun manevi kalesinin dış unsurlardan ziyade, ahlaki gevşeklik, sefahat ve kültürel özentilikle içten zayıflayabileceğini bildirir.", "Risale-i Nur Külliyatı, Tarihçe-i Hayat"),
        ("15. Ehl-i Hakikatin Vazifesi", "Gaflet ve eğlence gecelerinde ehl-i hakikatin ibadet, tefekkür ve manevi muhasebe ile meşgul olmasının önemini öğütler.", "Risale-i Nur Külliyatı, Lem'alar"),
        ("16. Taklitçiliğin Zilleti", "Kendi değerlerini bırakıp başkalarını körü körüne taklit eden toplumların manevi açıdan zayıf düşeceğini söyler.", "Risale-i Nur Külliyatı, Muhakemat"),
        ("17. Hırs ve İsrafın Kaynağı", "Yılbaşı piyangolarının ve gösterişli harcamaların toplumda hırsı, israfı ve gayrimeşru kazanç beklentisini körüklediğini ifade eder.", "Risale-i Nur Külliyatı, Lem'alar, 19. Lem'a"),
        ("18. Nefis ve Şeytanın Oyunu", "Sefih eğlencelerin nefis ve hevanın cazibesiyle birleşip insanın ebedî kazancını tehlikeye atabileceğini vurgular.", "Risale-i Nur Külliyatı, Sözler, 13. Söz"),
        ("19. Sünnetin Hıfzı ve Muhafazası", "Müslümanın hayatını Sünnet-i Seniyye ve meşru ölçülerle şekillendirmesinin, kalbi ve ahlakı koruduğunu belirtir.", "Risale-i Nur Külliyatı, Lem'alar, 4. Lem'a"),
        ("20. Manevi Kurtuluş Reçetesi", "Ahlaki yozlaşma ve batıl kutlamalardan korunmanın, Kur'an ahlakına ve bilinçli kulluğa yönelmekle mümkün olduğunu vurgular.", "Risale-i Nur Külliyatı, Asa-yı Musa"),
    ]
    kartlar = "".join(
        f"""
        <div class="bediuzzaman-box">
            <b>{baslik}:</b><br>
            {aciklama}<br>
            <small style="color: #6b21a8;">📖 Kaynak: <b>{kaynak}</b></small>
        </div>
        """
        for baslik, aciklama, kaynak in bediuzzaman_20_ornek
    )
    st.markdown(
        f"""
        <div class="mod-panel-3">
            <div class="panel-heading">📚 Bediüzzaman Said Nursî Hazretleri'nin Gözüyle Taklitçilik ve Kültürel Yozlaşma</div>
            <div class="panel-caption">Risale-i Nur Külliyatı ekseninde taklitçilik ve kültürel yozlaşmaya dair 20 başlık (tematik özet).</div>
            {kartlar}
        </div>
        """,
        unsafe_allow_html=True,
    )


def mod_akif() -> None:
    akif_siir_ve_gorusleri = [
        (
            "1. İlim ve Sanatta Ölçü, Taklitçilikte Uçurum",
            "Akif, hakikatin ve çalışmanın yerini gösteriş ve taklidinin almasını eleştirir; toplumun ayakta kalabilmesi için kendi öz değerlerini ve çalışkanlığını koruması gerektiğini vurgular.",
            "Safahat — Süleymaniye Kürsüsünde (tematik değerlendirme)",
        ),
        (
            "2. Gösteriş ve Sefahate Karşı Şahsiyet",
            "Dışa dönük, sorumsuz ve taklide dayalı bir hayat tarzının toplumsal direnci zayıflattığını; ferdin ve milletin kendi kimlik omurgasını muhafaza etmesi gerektiğini ifade eder.",
            "Safahat — Asım (tematik değerlendirme)",
        ),
        (
            "3. Gaflet ve Eğlence Yerine Muhasebe",
            "Toplumun içinde bulunduğu ağır şartlar karşısında gaflet, israf ve ölçüsüz eğlencelere yönelmenin çözüm üretmediğini; uyanıklık, emek ve ahlaki sorumluluk gerektiğini dile getirir.",
            "Safahat — Hakkın Sesleri (tematik değerlendirme)",
        ),
        (
            "4. Sözde Hakikat ve Samimiyet",
            "Kuru iddialar ve şekilci alışkanlıklar yerine, hayatın içinde karşılığı olan samimi duruşun ve hakikat bilincinin esas alınması gerektiğini savunur.",
            "Safahat — Süleymaniye Kürsüsünde",
        ),
    ]
    kartlar = "".join(
        f"""
        <div class="akif-box">
            <b>{baslik}:</b><br>
            {icerik}<br><br>
            <small style="color: #9f1239;">📖 <b>Kaynak / Eser:</b> {kaynak}</small>
        </div>
        """
        for baslik, icerik, kaynak in akif_siir_ve_gorusleri
    )
    st.markdown(
        f"""
        <div class="mod-panel-4">
            <div class="panel-heading">🖋️ Mehmet Akif Ersoy'un Batı Taklitçiliği ve Yılbaşı Üzerine Görüşleri</div>
            <div class="akif-box">
                <b>Millî Şairimiz Mehmet Akif Ersoy'un Safahat'taki Tahlilleri:</b><br>
                Mehmet Akif Ersoy, Osmanlı'nın son döneminden Cumhuriyet'in ilk yıllarına kadar toplumun içine düştüğü
                körü körüne taklitçiliği, yüzeysel özentiyi ve millî/ahlaki köklerden kopuşu sert bir dille eleştiren
                mütefekkirlerdendir. Akif'in yaklaşımında asıl mesele ilim ve tekniğin alınması değil; ahlaki ölçüler
                unutularak sefahat ve dış görünüş taklitçiliğine savrulmaktır.
            </div>
            {kartlar}
        </div>
        """,
        unsafe_allow_html=True,
    )


def mod_alim_gorusleri() -> None:
    alim_gorusleri_20 = [
        ("1. İmam-ı Âzam Ebû Hanîfe", "Gayrimüslimlerin dinî bayramlarında ve yılbaşı ritüellerinde tâzim ve kutlama amacıyla hareket etmenin itikadî ve fıkhî açıdan sakıncalar doğuracağı ifade edilir.", "Hanefî Fıkıh Geleneği / İlgili Fetva Mecmuaları (özet)"),
        ("2. İmam Ahmed bin Hanbel", "Müslümanın gayrimüslimlere mahsus dinî merasim ve bayram kutlamalarına ortak olması fıkhen sakıncalı görülmüştür.", "Ahkâmü Ehli'z-Zimme / Hanbelî Kaynakları (özet)"),
        ("3. İbn Teymiyye", "Ehl-i kitabın bayramlarına katılan ve onlara özgü gün âdetlerini taklit eden kimsenin dinî açıdan vebal altında kalacağı belirtilir.", "İktizâu's-Sırâti'l-Müstakîm (özet)"),
        ("4. İmam Gazzâlî", "Müslümanın şahsiyetini koruması gerekir; başka milletlerin batıl âdetlerini bayram gibi kutlamak gaflettir ve kalbi karartır.", "İhyâu Ulûmi'd-Dîn (özet)"),
        ("5. İmam Şâfiî", "Gayrimüslimlerin dinî alametleri olan ve aşırılık/sapma içeren kutlamalara iştirak etmek dinen uygun görülmez.", "el-Ümm / Şâfiî Fıkıh Kaynakları (özet)"),
        ("6. İbn Kayyim el-Cevziyye", "Ehl-i kitabın bayramlarını sahiplenmek veya kutlamak, dinin şiarları bakımından ağır bir sakınca olarak değerlendirilir.", "Ahkâmü Ehli'z-Zimme (özet)"),
        ("7. İmam Serahsî", "Gayrimüslimlerin dinî bayramlarına hürmet etmek veya o günleri kutlamak sakıncalı görülmüş, sakınılması vurgulanmıştır.", "el-Mebsût (özet)"),
        ("8. Kadı İyâz", "Başka inançlara ait merasimlere katılan ve onların âdetlerine özenen kimsenin itikadî açıdan dikkatli olması gerektiği ifade edilir.", "eş-Şifâ / İlgili Şerhler (özet)"),
        ("9. İbn Âbidîn", "Gayrimüslim bayramlarında onlara benzeşme kastıyla hareket etmek ve âdetlerini benimsemek fıkhen sakıncalıdır.", "Reddü'l-Muhtâr (özet)"),
        ("10. Allâme Mahmud el-Âlûsî", "Müslümanların gayrimüslimleri taklit etmesi ve onlara özgü günleri kutlaması nas ve şerh geleneğinde eleştirilir.", "Rûhu'l-Meânî (özet)"),
        ("11. İmam Nevevî", "Gayrimüslimlerin dinî bayramlarına katılan ve onlara benzeşen kimsenin dinî sorumluluk taşıyacağı belirtilir.", "el-Mecmû / Şerhu Sahîhi Müslim (özet)"),
        ("12. İmam Kurtubî", "Batıl kutlamalara iştirak, Furkân Suresi 72. ayette geçen 'zûr' kavramının tefsirinde değerlendirilen hususlar arasındadır.", "el-Câmi' li-Ahkâmi'l-Kur'ân (özet)"),
        ("13. Fahruddin Râzî", "Kültürel benzeşme, insanın kendi inancına olan saygısını zedeler ve ahlakî/ruhî yapıyı zayıflatır.", "Mefâtîhu'l-Gayb (Tefsîr-i Kebîr) (özet)"),
        ("14. Şeyhülislam İbn Kemal", "Müslümanların kendi değerleri dışında kalan günlerde ölçüsüz eğlence tertiplemesi İslâm'ın vakarına aykırı görülür.", "Fetâvâ / Osmanlı İlmî Geleneği (özet)"),
        ("15. İmam Tahâvî", "Müslüman toplumun gayrimüslimlerin örf ve âdetlerinden ayrışması ve şahsiyetli durması esastır.", "Şerhu Meâni'l-Âsâr (özet)"),
        ("16. İbn Hazm el-Endelüsî", "Gayrimüslimlerin dinî ibadet ve bayramlarına iştirak etmekten sakınmak gerekir.", "el-Muhallâ (özet)"),
        ("17. İmam Mâlik", "Müslümanların kiliselere gitmesi veya Ehl-i kitabın özel günlerinde onlara benzemesi fıkhî açıdan sakıncalı görülür.", "el-Müdevvene / Mâlikî Kaynakları (özet)"),
        ("18. Ahmed Ziyâeddin Gümüşhânevî", "Sünnet-i seniyyeyi bırakıp sefih âdetlere uymak manevî hayatı zedeler.", "Tasavvuf ve Ahlak Kaynakları (birincil atıf teyidi önerilir)"),
        ("19. Elmalılı Muhammed Hamdi Yazır", "Hak dini bırakıp batıl heveslere uymak insanı hüsrana götürür.", "Hak Dini Kur'an Dili (özet)"),
        ("20. Said Havvâ", "İslâm şahsiyetinin korunması için gayrimüslimlerin bayram ve yılbaşı ritüellerinden uzak durulmalıdır.", "İslâmî İncelemeler (birincil atıf teyidi önerilir)"),
    ]
    kartlar = "".join(
        f"""
        <div class="veli-card">
            <b>{baslik}:</b> {icerik}<br>
            <small style="color: #0f766e;">📖 <b>Kaynak / Eser:</b> {kaynak}</small>
        </div>
        """
        for baslik, icerik, kaynak in alim_gorusleri_20
    )
    st.markdown(
        f"""
        <div class="mod-panel-5">
            <div class="panel-heading">🌟 İslam Âlimlerinin Yılbaşı ve Noel Kutlamaları Hakkındaki Görüşleri (20 Örnek)</div>
            <div class="alim-grid">{kartlar}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


st.title("🧭 Yılbaşı ve Kültürel Hassasiyetler")

secili_idx = modul_secim_cubugu(
    BOLUM_META,
    baslik="Modüller (Görüntülemek istediğiniz başlığı seçin)",
)

MODUL_HARITASI: Dict[int, Callable[[], None]] = {
    0: mod_neden_kutlanmamali,
    1: mod_ayetler,
    2: mod_hadisler,
    3: mod_bediuzzaman,
    4: mod_akif,
    5: mod_alim_gorusleri,
}

MODUL_HARITASI.get(secili_idx, mod_neden_kutlanmamali)()

st.divider()
st.caption(INFO_NOTE)
st.markdown(f'<div class="legal-box">{LEGAL_WARNING}</div>', unsafe_allow_html=True)