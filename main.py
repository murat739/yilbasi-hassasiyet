# -*- coding: utf-8 -*-
"""
Yılbaşı ve Kültürel Hassasiyetler
Hızlı akan saat + hareketli kum saati, hadis-i şerif kayan yazı bandı,
mobil uyumlu 2 sütunlu modül seçici ve Türkçe içerikler.
"""

from typing import Any, Callable, Dict, List, Sequence, Tuple
import html
import re
import streamlit as st

st.set_page_config(
    page_title="YILBAŞI VE KÜLTÜREL HASSASİYETLER",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    [data-testid="stSidebar"], [data-testid="collapsedControl"] { display: none !important; }
    .block-container {
        padding-top: 0.9rem !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        max-width: 1280px;
    }

    *, *::before, *::after { box-sizing: border-box; }
    @media (hover: hover) {
        *, *::before, *::after {
            -webkit-user-select: none !important;
            -moz-user-select: none !important;
            -ms-user-select: none !important;
            user-select: none !important;
        }
    }
    html { scroll-behavior: smooth; }
    .main { background-color: #f8fafc; }
    .stApp { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }

    /* Banner: Metin solda, Hızlı Saat + Kum Saati sağda yan yana */
    .kum-saati-banner {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 18px;
        background: linear-gradient(135deg, #faf6ef 0%, #f3ece0 55%, #ebe2d2 100%);
        border: 2px solid #c9a66b;
        border-left: 7px solid #9a6b38;
        border-radius: 14px;
        padding: 16px 20px;
        margin-bottom: 14px;
        box-shadow: 0 6px 18px rgba(122, 92, 46, 0.10);
        color: #2f2a24;
    }
    .kum-saati-metin { flex: 1 1 auto; min-width: 0; }
    .kum-saati-metin h2 {
        margin: 0 0 6px 0;
        font-size: clamp(16px, 2.2vw, 22px);
        font-weight: 800;
        color: #6b441a;
        text-transform: uppercase;
        letter-spacing: 0.4px;
        line-height: 1.25;
    }
    .kum-saati-metin p {
        margin: 0;
        font-size: clamp(12px, 1.4vw, 13.5px);
        font-weight: 700;
        color: #3f372e;
        line-height: 1.55;
        text-transform: uppercase;
        letter-spacing: 0.25px;
    }

    .zaman-ikilisi {
        flex: 0 0 auto;
        display: flex;
        flex-direction: row;
        align-items: center;
        justify-content: center;
        gap: 12px;
    }
    .zaman-kutu {
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 4px;
        background: rgba(255, 255, 255, 0.72);
        border: 1.5px solid #d4b47c;
        border-radius: 12px;
        padding: 8px 10px;
    }
    .zaman-etiket {
        font-size: 10px;
        font-weight: 800;
        color: #6b441a;
        letter-spacing: 0.6px;
        text-transform: uppercase;
    }

    .hizli-saat-svg { width: 96px; height: 96px; overflow: visible; }
    .saat-akrep { transform-origin: 60px 60px; animation: akrep-don 6s linear infinite; }
    .saat-yelkovan { transform-origin: 60px 60px; animation: yelkovan-don 1.6s linear infinite; }
    .saat-saniye { transform-origin: 60px 60px; animation: saniye-don 0.55s linear infinite; }
    @keyframes akrep-don { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
    @keyframes yelkovan-don { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
    @keyframes saniye-don { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }

    .kum-saati-svg {
        width: 84px;
        height: 112px;
        overflow: visible;
        transform-origin: 64px 88px;
        animation: kum-saati-cevir 16s cubic-bezier(0.65, 0, 0.35, 1) infinite;
    }
    @keyframes kum-saati-cevir {
        0%, 42% { transform: rotate(0deg); }
        50%, 92% { transform: rotate(180deg); }
        100% { transform: rotate(360deg); }
    }
    .ust-kum-poligon { transform-origin: 64px 78px; animation: ust-kum-azal 16s linear infinite; }
    @keyframes ust-kum-azal {
        0% { transform: scaleY(1); }
        42%, 50% { transform: scaleY(0.08); }
        51% { transform: scaleY(1); }
        92%, 100% { transform: scaleY(0.08); }
    }
    .alt-kum-poligon { transform-origin: 64px 146px; animation: alt-kum-yuksel 16s linear infinite; }
    @keyframes alt-kum-yuksel {
        0% { transform: scaleY(0.12); }
        42%, 50% { transform: scaleY(1); }
        51% { transform: scaleY(0.12); }
        92%, 100% { transform: scaleY(1); }
    }
    .kum-akisi { stroke-dasharray: 8 10; animation: kum-akis-cizgi 0.45s linear infinite; }
    @keyframes kum-akis-cizgi { from { stroke-dashoffset: 0; } to { stroke-dashoffset: -18; } }

    /* Hadis-i Şerif kayan yazı bandı */
    .hadis-marquee-wrap {
        width: 100%;
        overflow: hidden;
        background: linear-gradient(90deg, #eef4fb 0%, #e2ecf8 50%, #eef4fb 100%);
        color: #1e3a5f;
        border: 2px solid #93b4d8;
        border-radius: 10px;
        padding: 10px 0;
        margin-bottom: 14px;
        box-shadow: 0 3px 10px rgba(30, 58, 95, 0.08);
    }
    .hadis-marquee-track {
        display: inline-flex;
        white-space: nowrap;
        will-change: transform;
        animation: hadis-kaydir 55s linear infinite;
    }
    .hadis-marquee-wrap:hover .hadis-marquee-track { animation-play-state: paused; }
    .hadis-marquee-item {
        font-size: 13px;
        font-weight: 800;
        letter-spacing: 0.4px;
        padding: 0 32px;
        color: #163252;
        text-transform: uppercase;
    }
    @keyframes hadis-kaydir { 0% { transform: translateX(0%); } 100% { transform: translateX(-50%); } }

    /* Modül butonları */
    div[data-testid="stButton"] button {
        min-height: 48px !important;
        border-radius: 10px !important;
        padding: 10px 12px !important;
        font-size: 12.5px !important;
        line-height: 1.25 !important;
        white-space: normal !important;
        width: 100% !important;
    }
    [class*="st-key-yilbasi_modul_secim_btn_0"] button { background-color: #fef3c7 !important; color: #78350f !important; border: 2px solid #d97706 !important; font-weight: 700 !important; }
    [class*="st-key-yilbasi_modul_secim_btn_1"] button { background-color: #dcfce7 !important; color: #14532d !important; border: 2px solid #16a34a !important; font-weight: 700 !important; }
    [class*="st-key-yilbasi_modul_secim_btn_2"] button { background-color: #dbeafe !important; color: #1e3a8a !important; border: 2px solid #2563eb !important; font-weight: 700 !important; }
    [class*="st-key-yilbasi_modul_secim_btn_3"] button { background-color: #f3e8ff !important; color: #581c87 !important; border: 2px solid #9333ea !important; font-weight: 700 !important; }
    [class*="st-key-yilbasi_modul_secim_btn_4"] button { background-color: #ffe4e6 !important; color: #881337 !important; border: 2px solid #e11d48 !important; font-weight: 700 !important; }
    [class*="st-key-yilbasi_modul_secim_btn_5"] button { background-color: #ccfbf1 !important; color: #134e4a !important; border: 2px solid #0d9488 !important; font-weight: 700 !important; }
    div[data-testid="stButton"] button[kind="primary"] { box-shadow: 0 0 0 3px rgba(15, 23, 42, 0.25) !important; transform: translateY(-1px); }

    /* Modül panelleri */
    .mod-panel-0, .mod-panel-1, .mod-panel-2, .mod-panel-3, .mod-panel-4, .mod-panel-5 {
        border-radius: 12px; padding: 22px 24px; margin-bottom: 18px; color: #1e293b;
    }
    .mod-panel-0 { background: linear-gradient(180deg, #fffbeb 0%, #fde68a 100%); border: 2px solid #d97706; border-top: 7px solid #b45309; box-shadow: 0 4px 14px rgba(217, 119, 6, 0.14); }
    .mod-panel-1 { background: linear-gradient(180deg, #f0fdf4 0%, #bbf7d0 100%); border: 2px solid #16a34a; border-top: 7px solid #15803d; box-shadow: 0 4px 14px rgba(22, 163, 74, 0.14); }
    .mod-panel-2 { background: linear-gradient(180deg, #eff6ff 0%, #bfdbfe 100%); border: 2px solid #2563eb; border-top: 7px solid #1d4ed8; box-shadow: 0 4px 14px rgba(37, 99, 235, 0.14); }
    .mod-panel-3 { background: linear-gradient(180deg, #faf5ff 0%, #e9d5ff 100%); border: 2px solid #9333ea; border-top: 7px solid #7e22ce; box-shadow: 0 4px 14px rgba(147, 51, 234, 0.14); }
    .mod-panel-4 { background: linear-gradient(180deg, #fff1f2 0%, #fecdd3 100%); border: 2px solid #e11d48; border-top: 7px solid #be123c; box-shadow: 0 4px 14px rgba(225, 29, 72, 0.14); }
    .mod-panel-5 { background: linear-gradient(180deg, #f0fdfa 0%, #99f6e4 100%); border: 2px solid #0d9488; border-top: 7px solid #0f766e; box-shadow: 0 4px 14px rgba(13, 148, 136, 0.14); }

    .panel-heading { font-size: clamp(18px, 2.5vw, 24px); font-weight: 800; color: #0f172a; margin: 0 0 8px 0; line-height: 1.3; text-transform: uppercase; word-break: break-word; }
    .panel-caption { font-size: clamp(12.5px, 1.5vw, 13.5px); color: #334155; margin: 0 0 16px 0; text-transform: uppercase; line-height: 1.5; }

    .legal-box {
        background-color: #ece6da; border: 1.5px solid #b5a994; border-radius: 14px;
        padding: 20px 24px; font-size: 13.5px; color: #2b2926;
        margin-top: 24px; margin-bottom: 14px; box-shadow: 0 2px 6px rgba(0,0,0,0.05);
        line-height: 1.7; word-break: break-word;
    }
    .legal-title { color: #6e3b17; font-weight: 800; font-size: 16px; letter-spacing: 0.2px; margin-bottom: 12px; }
    .legal-box p { margin: 0 0 10px 0; }
    .legal-box p:last-child { margin-bottom: 0; }

    .neden-box, .ayet-box, .hadis-box, .bediuzzaman-box, .akif-box {
        background-color: #ffffff; padding: 15px; border-radius: 6px; margin-bottom: 14px;
        line-height: 1.6; box-shadow: 0 1px 3px rgba(0,0,0,0.06); text-transform: uppercase;
        word-break: break-word; overflow-wrap: anywhere;
    }
    .neden-box { border-left: 5px solid #d97706; }
    .ayet-box { border-left: 5px solid #16a34a; }
    .hadis-box { border-left: 5px solid #2563eb; }
    .bediuzzaman-box { border-left: 5px solid #9333ea; }
    .akif-box { border-left: 5px solid #e11d48; }

    .alim-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
    .veli-card {
        background-color: #ffffff; padding: 15px; border-radius: 6px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.08); border-top: 4px solid #0d9488;
        line-height: 1.6; text-transform: uppercase; word-break: break-word; overflow-wrap: anywhere;
    }

    @media (max-width: 768px) {
        .kum-saati-banner { flex-direction: column; text-align: center; padding: 14px; gap: 14px; }
        .zaman-ikilisi { width: 100%; gap: 10px; }
        .zaman-kutu { flex: 1 1 0; padding: 8px 6px; }
        .hizli-saat-svg { width: 82px; height: 82px; }
        .kum-saati-svg { width: 72px; height: 96px; }
        .hadis-marquee-item { font-size: 12px; padding: 0 20px; }
        .mod-panel-0, .mod-panel-1, .mod-panel-2, .mod-panel-3, .mod-panel-4, .mod-panel-5 { padding: 14px; margin-bottom: 14px; }
        .legal-box { padding: 14px; font-size: 12.5px; margin-top: 16px; }
        .legal-title { font-size: 14.5px; }
        .neden-box, .ayet-box, .hadis-box, .bediuzzaman-box, .akif-box, .veli-card { padding: 12px; font-size: 13px; margin-bottom: 10px; }
        .alim-grid { grid-template-columns: 1fr; gap: 10px; }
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


def tr_upper(metin: str) -> str:
    """Türkçe karakter kurallarına (i -> İ, ı -> I) uygun büyük harf dönüşümü."""
    return metin.replace("i", "İ").replace("ı", "I").upper()


def numara_temizle(baslik: str) -> str:
    """Başlıktaki '1. ', '2. ' gibi sıra numaralarını kaldırır."""
    return re.sub(r"^\s*\d+\.\s*", "", baslik).strip()


AYETLER_DATA: List[Tuple[str, str, str]] = [
    ("FURKÂN SURESİ, 72. AYET", "“ONLAR YALAN YERE ŞAHİTLİK ETMEZLER; BOŞ VE ANLAMSIZ ŞEYLERLE KARŞILAŞTIKLARINDA İSE VAKARLA (ORADAN) GEÇİP GİDERLER.”", "DİYANET İŞLERİ BAŞKANLIĞI (DİB) KUR'AN YOLU MEALİ"),
    ("CÂSİYE SURESİ, 18. AYET", "“SONRA DA SENİ DİN HUSUSUNDA AÇIK BİR ŞERİAT (YOL) ÜZERE KILDIK; ARTIK SEN ONA UY, BİLMEYENLERİN HEVESLERİNE UYMA.”", "DİYANET İŞLERİ BAŞKANLIĞI (DİB) KUR'AN YOLU MEALİ"),
    ("ÂL-İ İMRÂN SURESİ, 19. AYET", "“ŞÜPHESİZ ALLAH KATINDA DİN İSLÂM'DIR...”", "DİYANET İŞLERİ BAŞKANLIĞI (DİB) KUR'AN YOLU MEALİ"),
    ("BAKARA SURESİ, 120. AYET", "“SEN ONLARIN DİNLERİNE UYMADIKÇA NE YAHUDİLER NE DE HRİSTİYANLAR ASLA SENDEN RAZI OLMAZLAR...”", "DİYANET İŞLERİ BAŞKANLIĞI (DİB) KUR'AN YOLU MEALİ"),
    ("MÂİDE SURESİ, 51. AYET", "“EY İMAN EDENLER! YAHUDİLERİ VE HRİSTİYANLARI DOST (VE VELİ) EDİNMEYİN. ONLAR BİRBİRLERİNİN DOSTUDURLAR. SİZDEN KİM ONLARI DOST EDİNİRSE ŞÜPHESİZ O DA ONLARDANDIR...”", "DİYANET İŞLERİ BAŞKANLIĞI (DİB) KUR'AN YOLU MEALİ"),
]

HADISLER_DATA: List[Tuple[str, str, str]] = [
    ("1. Benzeşme İlkesi", "“Kim bir kavme benzeşirse, o ondandır.”", "Ebû Dâvûd, Libâs, 4 (Hadis no: 4031)"),
    ("2. Önceki Milletlerin Yoluna Uyma", "“Andolsun ki siz, sizden önceki milletlerin yollarına karış karış, adım adım uyacaksınız. Hatta onlar bir keler deliğine girseler, siz de onların arkasından gireceksiniz.”", "Buhârî, Enbiyâ, 50; İ'tisâm, 14; Müslim, İlim, 6"),
    ("3. Sünnete Sarılma ve Bid'at", "“Sözlerin en hayırlısı Allah'ın kitabıdır. Yolların en hayırlısı Muhammed'in yoludur. İşlerin en kötüleri ise sonradan çıkarılan bid'atlardır. Her bid'at dalalettir.”", "Müslim, Cum'a, 43 (Hadis no: 867)"),
    ("4. Fiten ve Taklit Uyarısı", "“Kıyamete yakın öyle karanlık fitneler olacak ki, kişi mümin olarak sabahlar, kâfir olarak akşamlar...”", "Müslim, Fiten, 116"),
]

BEDIUZZAMAN_DATA: List[Tuple[str, str, str]] = [
    ("1. Sünnet-i Seniyye Yerine Batı Âdetleri", "Kendi medeniyet değerlerinden uzaklaşıp sefih gelenekleri benimsemenin ahlaki çöküntü getirdiğini ifade eder.", "Risale-i Nur Külliyatı, Lem'alar, 11. Lem'a"),
    ("2. Sefahatin Eğlence Adıyla Sunulması", "Yılbaşı eğlenceleri gibi kutlamaların, gençleri cezbeden sefahat ortamlarına dönüşebileceğine dikkat çeker.", "Risale-i Nur Külliyatı, Mektûbât, 29. Mektup"),
    ("3. İçtimai Hayatın Zayıflaması", "Bilim ve tekniğin faydalı yönleri alınırken, ahlakı zedeleyen alışkanlıkların taklit edilmesinin toplumsal yapıyı zayıflattığını vurgular.", "Risale-i Nur Külliyatı, Hutbe-i Şamiye"),
    ("4. Geçici Heveslere Kapılma", "Geçici ve sefih eğlencelere kapılanların, manevi huzur ve hakikat ölçülerinden uzaklaşabileceğini belirtir.", "Risale-i Nur Külliyatı, Sözler, 30. Söz"),
    ("5. Millî Şahsiyetin Muhafazası", "Öz kimliği ve ahlaki değerleri bırakıp başka milletlerin âdetlerine özenmenin kimlik kaybına yol açtığını vurgular.", "Risale-i Nur Külliyatı, Mektûbât, Hakikat Çekirdekleri"),
    ("6. Kumar ve Alkol Bataklığı", "Kumar, alkol ve israf gibi unsurların toplumsal ahlakı ve bereketi zedelediğini ifade eder.", "Risale-i Nur Külliyatı, Lem'alar, 14. Lem'a"),
    ("7. Hırs ve Piyango İsrafı", "Şans oyunları ve gösterişli harcamaların toplumda hırsı ve israfı körüklediğini belirtir.", "Risale-i Nur Külliyatı, Lem'alar, 19. Lem'a"),
    ("8. Hakiki Medeniyet Ölçüsü", "Hakiki medeniyetin fazilet ve ahlaki kemal olduğunu; sefahatin medeniyet sayılamayacağını açıklar.", "Risale-i Nur Külliyatı, Barla Lahikası"),
    ("9. Gençliğin Manevi Muhafazası", "Sefih eğlencelerin genç nesilleri millî ve manevi değerlerinden koparma riski taşıdığını vurgular.", "Risale-i Nur Külliyatı, Emirdağ Lahikası"),
    ("10. Ömür Sermayesi ve Gaflet", "Ömür sermayesini gaflet ve eğlence içinde tüketmenin hayatın hikmetine aykırı olduğunu belirtir.", "Risale-i Nur Külliyatı, Mesnevî-i Nuriye"),
    ("11. Taklitçiliğin Zilleti", "Kendi değerlerini bırakıp körü körüne taklide yönelmenin manevi zayıflık doğurduğunu ifade eder.", "Risale-i Nur Külliyatı, Muhakemat"),
    ("12. Sünnetin Hıfzı", "Hayatı Sünnet-i Seniyye ve meşru ölçülerle şekillendirmenin kalbi ve ahlakı koruduğunu vurgular.", "Risale-i Nur Külliyatı, Lem'alar, 4. Lem'a"),
]

ALIM_DATA: List[Tuple[str, str, str]] = [
    ("1. İmam-ı Âzam Ebû Hanîfe", "Gayrimüslimlerin dinî bayramlarında tâzim ve kutlama amacıyla hareket etmenin itikadî ve fıkhî sakıncalar doğuracağı ifade edilir.", "Hanefî Fıkıh Geleneği / Fetva Mecmuaları"),
    ("2. İmam Ebû Yusuf & İmam Muhammed", "Ehl-i kitabın özel günlerinde onlara mahsus şiarların benimsenmesinin sakıncalı olduğu belirtilir.", "el-Fetâvâ'l-Haniyye / Hanefî Kaynakları"),
    ("3. İmam Mâlik", "Gayrimüslimlerin dinî merasim ve bayram günlerinde onlara benzemenin sakıncalı olduğu kaydedilir.", "el-Müdevvene / Mâlikî Kaynakları"),
    ("4. İmam Şâfiî", "Gayrimüslimlerin dinî alametleri olan kutlamalara iştirak etmenin uygun görülmediği ifade edilir.", "el-Ümm / Şâfiî Fıkıh Kaynakları"),
    ("5. İmam Ahmed bin Hanbel", "Gayrimüslimlere mahsus dinî merasim ve bayram kutlamalarına ortak olmanın sakıncalı olduğu bildirilir.", "Ahkâmü Ehli'z-Zimme / Hanbelî Kaynakları"),
    ("6. İbn Teymiyye", "Ehl-i kitabın bayramlarına katılan ve onlara özgü gün âdetlerini taklit edenin vebal altında kalacağı vurgulanır.", "İktizâu's-Sırâti'l-Müstakîm"),
    ("7. İbn Kayyim el-Cevziyye", "Gayrimüslim bayramlarını sahiplenmek veya kutlamak dinin şiarları bakımından sakıncalı görülür.", "Ahkâmü Ehli'z-Zimme"),
    ("8. İmam Gazzâlî", "Başka milletlerin batıl âdetlerini bayram gibi kutlamanın gaflet olduğu ve kalbi kararttığı belirtilir.", "İhyâu Ulûmi'd-Dîn"),
    ("9. İmam Serahsî", "Gayrimüslimlerin dinî bayramlarına hürmet etmek veya o günleri kutlamak sakıncalı sayılır.", "el-Mebsût"),
    ("10. İbn Âbidîn", "Gayrimüslim bayramlarında benzeşme kastıyla hareket etmek ve âdetlerini benimsemek fıkhen sakıncalıdır.", "Reddü'l-Muhtâr"),
    ("11. İmam Kurtubî", "Batıl kutlamalara iştirak, Furkân 72'deki 'zûr' tefsirinde değerlendirilen hususlar arasındadır.", "el-Câmi' li-Ahkâmi'l-Kur'ân"),
    ("12. Elmalılı Muhammed Hamdi Yazır", "Hak ölçülerden sapıp batıl heveslere uymanın toplumsal ve manevî zarar doğurduğu ifade edilir.", "Hak Dini Kur'an Dili"),
]

UI_TEXT: Dict[str, Any] = {
    "app_title": "🧭 YILBAŞI VE KÜLTÜREL HASSASİYETLER",
    "banner_title": "⏳ ÖMÜR SERMAYESİ VE GEÇEN ZAMAN",
    "banner_text": "ZAMAN DURMAKSIZIN AKMAKTADIR; HER GEÇEN AN GERİ DÖNMEZ. BİLİNÇLİ İLETİŞİM, EMPATİ VE ORTAK DEĞERLERLE ÖMRÜ SORUMLULUK BİLİNCİYLE DEĞERLENDİRİN.",
    "aria_time_pair": "HIZLI SAAT VE HAREKETLİ KUM SAATİ",
    "aria_fast_clock": "HIZLI AKAN SAAT",
    "aria_hourglass": "HAREKETLİ KUM SAATİ",
    "label_fast_clock": "HIZLI SAAT",
    "label_hourglass": "KUM SAATİ",
    "modules_heading": "MODÜLLER (GÖRÜNTÜLEMEK İSTEDİĞİNİZ BAŞLIĞI SEÇİN)",
    "menu_options": [
        "🛑 NEDEN KUTLANMAMALI? (GEREKÇELER)",
        "📖 AYET VE KAYNAK REHBERİ",
        "⚡ HADİS VE BENZEŞMEME REHBERİ",
        "📚 Bediüzzaman Said Nursî",
        "🖋️ Mehmet Akif Ersoy",
        "🌟 İSLAM ÂLİMLERİNİN GÖRÜŞLERİ",
    ],
    "source_label": "KAYNAK",
    "neden_heading": "🛑 MİLADİ YILBAŞI VE NOEL KUTLAMALARI NEDEN YAPILMAMALIDIR?",
    "neden_items": [
        ("1. AKİDEVİ ESASLAR VE KÜLTÜREL KÖKENLER:", "NOEL KÜLTÜRÜ VE İLİŞKİLİ UNSURLARIN KENDİ İNANÇ ESASLARIMIZLA DEĞERLENDİRİLMESİ."),
        ("2. KÜLTÜREL KİMLİK VE BENZEŞMEME İLKESİ:", "KENDİ DİNÎ VE KÜLTÜREL ÇİZGİLERİN KORUNMASI."),
        ("3. İSRAF, KUMAR (PİYANGO) VE ALKOL:", "AŞIRILIKLARDAN UZAK DURULMASI."),
    ],
    "ayet_heading": "📖 KUR'AN-I KERİM'DE KÜLTÜREL BENZEŞMEME (KAYNAK REHBERİ)",
    "hadis_heading": "⚡ HADİS GELENEĞİNDE BENZEŞMEME İLKESİ (KAYNAK REHBERİ)",
    "bediuzzaman_heading": "📚 Bediüzzaman Said Nursî",
    "bediuzzaman_caption": "RİSALE-İ NUR KÜLLİYATI EKSENİNDE 12 TEMATİK BAŞLIK.",
    "akif_heading": "🖋️ Mehmet Akif Ersoy'un Batı Taklitçiliği Üzerine Yaklaşımı",
    "akif_intro_title": "SAFAHAT EKSENİNDE TEMATİK DEĞERLENDİRME:",
    "akif_intro_body": "ASIL MESELE İLİM VE TEKNİĞİN ALINMASI DEĞİL; AHLAKİ ÖLÇÜLER UNUTULARAK SEFAHAT VE DIŞ GÖRÜNÜŞ TAKLİTÇİLİĞİNE SAVRULMAKTIR.",
    "akif_items": [
        ("1. İlim ve Sanatta Ölçü", "Gösteriş ve taklitçiliğin eleştirisi.", "Safahat — Süleymaniye Kürsüsünde"),
        ("2. Gösteriş ve Sefahate Karşı Şahsiyet", "Toplumsal direncin korunması.", "Safahat — Asım"),
        ("3. Gaflet Yerine Muhasebe", "Uyanıklık ve ahlaki sorumluluk.", "Safahat — Hakkın Sesleri"),
        ("4. Sözde Hakikat ve Samimiyet", "Şekilci alışkanlıklar yerine samimi duruş.", "Safahat — Süleymaniye Kürsüsünde"),
    ],
    "alim_heading": "🌟 İSLAM ÂLİMLERİNİN GÖRÜŞLERİ (12 GÖRÜŞ)",
    "alim_caption": "MOBİLDE TEK SÜTUN, MASAÜSTÜNDE İKİ SÜTUN.",
    "info_note": "💡 Bilgi Notu: Bulut sunucularda uyku moduna geçen uygulama 'Yes, get this app back up!' ile yeniden açılabilir.",
    "legal_warning": (
        '<div class="legal-title">⚖️ KAYNAKÇA, YAPAY ZEKÂ VE YASAL BİLGİLENDİRME</div>'
        "<p>Bu platformda sunulan Kur'an-ı Kerim mealleri, açıklamalar ve hadis-i şerif rivayetleri konuyla ilişkili olarak yapay zekâ destekli sistemler tarafından derlenmiş, seçilmiş veya eşleştirilmiştir. Ayet meallerinde başta Diyanet İşleri Başkanlığı yayınları olmak üzere ilgili içeriklerin hemen altında belirtilen kaynaklardan alıntı yapılmakta ve yararlanılmaktadır. Hadis-i şerifler ve diğer rivayetlerde ise her bir metnin altında yer alan kaynak bilgisi esas alınmaktadır.</p>"
        "<p>Yapay zekâ tarafından yapılan eşleştirme, özetleme veya kaynak yönlendirmelerinde bağlam, tercüme, hadis numarası, sıhhat derecesi ya da atıf hataları oluşabilir. Metinlerin orijinal bağlamı, tefsir/şerh açıklamaları ve ilmî doğruluğu için her zaman ilgili temel eserlere ve yetkili dinî/resmî kaynaklara başvurulması tavsiye edilir.</p>"
        "<p>Bu site yalnızca bilgilendirme, araştırma ve ön inceleme amaçlı bir derleme aracıdır; resmî fetva, ilmî hüküm veya bağlayıcı dinî tavsiye niteliği taşımaz. Bilgi paylaşımı amaçlıdır; ticareti yapılmaz. İzinsiz kopyalanamaz ve farklı bir amaçla kullanılamaz. İçeriklerin kullanımından veya olası yorum/eksikliklerden doğabilecek doğrudan ya da dolaylı hiçbir zarardan yazılım geliştirici sorumlu tutulamaz.</p>"
    ),
}


def buyuk_kum_saati_bandi(t: Dict[str, Any]) -> None:
    st.markdown(
        f'<div class="kum-saati-banner"><div class="kum-saati-metin"><h2>{html.escape(t["banner_title"])}</h2><p>{html.escape(t["banner_text"])}</p></div><div class="zaman-ikilisi" aria-label="{html.escape(t["aria_time_pair"])}"><div class="zaman-kutu"><svg class="hizli-saat-svg" viewBox="0 0 120 120" role="img" aria-label="{html.escape(t["aria_fast_clock"])}"><defs><radialGradient id="saatKadran" cx="40%" cy="35%" r="65%"><stop offset="0%" stop-color="#fffdf8" /><stop offset="100%" stop-color="#efe3cb" /></radialGradient></defs><circle cx="60" cy="60" r="54" fill="url(#saatKadran)" stroke="#8c5e2b" stroke-width="4" /><circle cx="60" cy="60" r="46" fill="none" stroke="#c9a66b" stroke-width="1.5" stroke-dasharray="3 6" /><g class="saat-akrep"><line x1="60" y1="60" x2="60" y2="33" stroke="#5c3a16" stroke-width="5" stroke-linecap="round" /></g><g class="saat-yelkovan"><line x1="60" y1="60" x2="60" y2="19" stroke="#9a6b38" stroke-width="3.5" stroke-linecap="round" /></g><g class="saat-saniye"><line x1="60" y1="69" x2="60" y2="15" stroke="#dc2626" stroke-width="2" stroke-linecap="round" /></g><circle cx="60" cy="60" r="4.5" fill="#5c3a16" /></svg><span class="zaman-etiket">{html.escape(t["label_fast_clock"])}</span></div><div class="zaman-kutu"><svg class="kum-saati-svg" viewBox="0 0 128 176" role="img" aria-label="{html.escape(t["aria_hourglass"])}"><defs><linearGradient id="kumRengi" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" stop-color="#e5b869" /><stop offset="100%" stop-color="#9a6b38" /></linearGradient></defs><rect x="14" y="8" width="100" height="14" rx="5" fill="#8c5e2b" stroke="#c9a66b" stroke-width="2" /><rect x="14" y="154" width="100" height="14" rx="5" fill="#8c5e2b" stroke="#c9a66b" stroke-width="2" /><path d="M26 22 H102 C102 62, 74 78, 64 88 C74 98, 102 114, 102 154 H26 C26 114, 54 98, 64 88 C54 78, 26 62, 26 22 Z" fill="#fefcf7" fill-opacity="0.45" stroke="#7c5228" stroke-width="3" /><polygon class="ust-kum-poligon" points="34,32 94,32 64,84" fill="url(#kumRengi)" /><line class="kum-akisi" x1="64" y1="84" x2="64" y2="148" stroke="#b47b38" stroke-width="4" stroke-linecap="round" /><polygon class="alt-kum-poligon" points="32,148 96,148 64,114" fill="url(#kumRengi)" /></svg><span class="zaman-etiket">{html.escape(t["label_hourglass"])}</span></div></div></div>',
        unsafe_allow_html=True,
    )


def hadis_kayan_yazi_bandi(t: Dict[str, Any]) -> None:
    parcalar = "".join(
        f'<span class="hadis-marquee-item">⚡ {html.escape(tr_upper(numara_temizle(baslik)))}: '
        f'{html.escape(tr_upper(metin))} '
        f'({html.escape(tr_upper(t["source_label"]))}: {html.escape(kaynak)})</span>'
        for baslik, metin, kaynak in HADISLER_DATA
    )
    st.markdown(
        f'<div class="hadis-marquee-wrap"><div class="hadis-marquee-track">{parcalar}{parcalar}</div></div>',
        unsafe_allow_html=True,
    )


def modul_secim_cubugu(
    bolumler: Sequence[Dict[str, str]],
    baslik: str,
    anahtar: str = "yilbasi_modul_secim",
    mobil_sutun: int = 2,
) -> int:
    if not bolumler:
        return 0
    k_aktif = f"{anahtar}_aktif_idx"
    if k_aktif not in st.session_state:
        st.session_state[k_aktif] = 0
    sutun_sayisi = max(1, min(mobil_sutun, len(bolumler)))
    with st.container(border=True):
        st.markdown(f"**{html.escape(tr_upper(baslik))}**")
        for baslangic in range(0, len(bolumler), sutun_sayisi):
            satir = bolumler[baslangic : baslangic + sutun_sayisi]
            cols = st.columns(len(satir))
            for offset, b in enumerate(satir):
                idx = baslangic + offset
                secili = st.session_state[k_aktif] == idx
                with cols[offset]:
                    if st.button(
                        f"{'● ' if secili else ''}{tr_upper(b['ad'])}",
                        key=f"{anahtar}_btn_{idx}",
                        type="primary" if secili else "secondary",
                        use_container_width=True,
                    ):
                        st.session_state[k_aktif] = idx
                        st.rerun()
    st.divider()
    return int(st.session_state[k_aktif])


def mod_neden_kutlanmamali(t: Dict[str, Any]) -> None:
    kutular = "".join(
        f'<div class="neden-box"><b>{html.escape(tr_upper(b))}</b><br>{html.escape(tr_upper(i))}</div>'
        for b, i in t["neden_items"]
    )
    st.markdown(f'<div class="mod-panel-0"><div class="panel-heading">{html.escape(t["neden_heading"])}</div>{kutular}</div>', unsafe_allow_html=True)


def mod_ayetler(t: Dict[str, Any]) -> None:
    kartlar = "".join(
        f'<div class="ayet-box"><b>📖 {html.escape(tr_upper(b))}:</b><br>{html.escape(tr_upper(m))}<br><small style="color:#047857;"><i>{html.escape(t["source_label"])}: {html.escape(k)}</i></small></div>'
        for b, m, k in AYETLER_DATA
    )
    st.markdown(f'<div class="mod-panel-1"><div class="panel-heading">{html.escape(t["ayet_heading"])}</div>{kartlar}</div>', unsafe_allow_html=True)


def mod_hadisler(t: Dict[str, Any]) -> None:
    kartlar = "".join(
        f'<div class="hadis-box"><b>⚡ {html.escape(tr_upper(b))}:</b><br><i>{html.escape(tr_upper(m))}</i><br><b>{html.escape(t["source_label"])}:</b> {html.escape(k)}</div>'
        for b, m, k in HADISLER_DATA
    )
    st.markdown(f'<div class="mod-panel-2"><div class="panel-heading">{html.escape(t["hadis_heading"])}</div>{kartlar}</div>', unsafe_allow_html=True)


def mod_bediuzzaman(t: Dict[str, Any]) -> None:
    kartlar = "".join(
        f'<div class="bediuzzaman-box"><b>{html.escape(tr_upper(b))}:</b><br>{html.escape(tr_upper(a))}<br><small style="color:#6b21a8;">📖 {html.escape(t["source_label"])}: <b>{html.escape(k)}</b></small></div>'
        for b, a, k in BEDIUZZAMAN_DATA
    )
    st.markdown(
        f'<div class="mod-panel-3"><div class="panel-heading">{html.escape(t["bediuzzaman_heading"])}</div><div class="panel-caption">{html.escape(t["bediuzzaman_caption"])}</div>{kartlar}</div>',
        unsafe_allow_html=True,
    )


def mod_akif(t: Dict[str, Any]) -> None:
    kartlar = "".join(
        f'<div class="akif-box"><b>{html.escape(tr_upper(b))}:</b><br>{html.escape(tr_upper(i))}<br><small style="color:#9f1239;">📖 <b>{html.escape(t["source_label"])}:</b> {html.escape(k)}</small></div>'
        for b, i, k in t["akif_items"]
    )
    st.markdown(
        f'<div class="mod-panel-4"><div class="panel-heading">{html.escape(t["akif_heading"])}</div><div class="akif-box"><b>{html.escape(t["akif_intro_title"])}</b><br>{html.escape(t["akif_intro_body"])}</div>{kartlar}</div>',
        unsafe_allow_html=True,
    )


def mod_alim_gorusleri(t: Dict[str, Any]) -> None:
    kartlar = "".join(
        f'<div class="veli-card"><b>{html.escape(tr_upper(b))}:</b> {html.escape(tr_upper(o))}<br><small style="color:#0f766e;">📖 <b>{html.escape(t["source_label"])}:</b> {html.escape(k)}</small></div>'
        for b, o, k in ALIM_DATA
    )
    st.markdown(
        f'<div class="mod-panel-5"><div class="panel-heading">{html.escape(t["alim_heading"])}</div><div class="panel-caption">{html.escape(t["alim_caption"])}</div><div class="alim-grid">{kartlar}</div></div>',
        unsafe_allow_html=True,
    )


MODUL_HARITASI: Dict[int, Callable[[Dict[str, Any]], None]] = {
    0: mod_neden_kutlanmamali,
    1: mod_ayetler,
    2: mod_hadisler,
    3: mod_bediuzzaman,
    4: mod_akif,
    5: mod_alim_gorusleri,
}


def main() -> None:
    t = UI_TEXT
    st.title(t["app_title"])

    bolum_meta = [{"id": f"bolum-{i + 1}", "ad": ad} for i, ad in enumerate(t["menu_options"])]
    buyuk_kum_saati_bandi(t)
    hadis_kayan_yazi_bandi(t)

    secili_idx = modul_secim_cubugu(bolum_meta, baslik=t["modules_heading"])
    st.markdown(f'<div id="{html.escape(bolum_meta[secili_idx]["id"])}"></div>', unsafe_allow_html=True)

    MODUL_HARITASI.get(secili_idx, mod_neden_kutlanmamali)(t)

    st.divider()
    st.caption(tr_upper(t["info_note"]))
    st.markdown(f'<div class="legal-box">{t["legal_warning"]}</div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()