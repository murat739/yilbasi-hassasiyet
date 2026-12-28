# -*- coding: utf-8 -*-
"""
Yılbaşı ve Kültürel Hassasiyetler
Yalnızca Türkçe arayüz, doğrudan seçili modül görünümü, her modül kutucuğu ve penceresine ayrı renk.
"""

from typing import Callable, Dict, List, Sequence
import html
import streamlit as st


# Sayfa Yapılandırması
st.set_page_config(
    page_title="YILBAŞI VE KÜLTÜREL HASSASİYETLER",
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

    /* Açık, gözü yormayan Büyük Hareketli Kum Saati Bannerı */
    .kum-saati-banner {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 24px;
        background: linear-gradient(135deg, #faf6ef 0%, #f3ece0 55%, #ebe2d2 100%);
        border: 2px solid #c9a66b;
        border-left: 7px solid #9a6b38;
        border-radius: 14px;
        padding: 18px 26px;
        margin-bottom: 16px;
        box-shadow: 0 6px 18px rgba(122, 92, 46, 0.10);
        color: #2f2a24;
    }
    .kum-saati-metin h2 {
        margin: 0 0 8px 0;
        font-size: 21px;
        font-weight: 800;
        color: #6b441a;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .kum-saati-metin p {
        margin: 0;
        font-size: 13.5px;
        font-weight: 700;
        color: #3f372e;
        line-height: 1.6;
        text-transform: uppercase;
        letter-spacing: 0.3px;
    }
    .kum-saati-sahne {
        flex: 0 0 150px;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .kum-saati-svg {
        width: 128px;
        height: 176px;
        overflow: visible;
        transform-origin: 64px 88px;
        animation: kum-saati-cevir 16s cubic-bezier(0.65, 0, 0.35, 1) infinite;
    }
    @keyframes kum-saati-cevir {
        0%, 42%   { transform: rotate(0deg); }
        50%, 92%  { transform: rotate(180deg); }
        100%      { transform: rotate(360deg); }
    }
    .ust-kum-poligon {
        transform-origin: 64px 78px;
        animation: ust-kum-azal 16s linear infinite;
    }
    @keyframes ust-kum-azal {
        0%        { transform: scaleY(1); }
        42%, 50%  { transform: scaleY(0.08); }
        51%       { transform: scaleY(1); }
        92%, 100% { transform: scaleY(0.08); }
    }
    .alt-kum-poligon {
        transform-origin: 64px 146px;
        animation: alt-kum-yuksel 16s linear infinite;
    }
    @keyframes alt-kum-yuksel {
        0%        { transform: scaleY(0.12); }
        42%, 50%  { transform: scaleY(1); }
        51%       { transform: scaleY(0.12); }
        92%, 100% { transform: scaleY(1); }
    }
    .kum-akisi {
        stroke-dasharray: 8 10;
        animation: kum-akis-cizgi 0.45s linear infinite;
    }
    @keyframes kum-akis-cizgi {
        from { stroke-dashoffset: 0; }
        to   { stroke-dashoffset: -18; }
    }
    @media (max-width: 768px) {
        .kum-saati-banner { flex-direction: column; text-align: center; }
    }

    /* Açık, gözü yormayan Hadis-i Şerif Kayan Yazı Bandı */
    .hadis-marquee-wrap {
        width: 100%;
        overflow: hidden;
        background: linear-gradient(90deg, #eef4fb 0%, #e2ecf8 50%, #eef4fb 100%);
        color: #1e3a5f;
        border: 2px solid #93b4d8;
        border-radius: 10px;
        padding: 11px 0;
        margin-bottom: 16px;
        box-shadow: 0 3px 10px rgba(30, 58, 95, 0.08);
        position: relative;
    }
    .hadis-marquee-track {
        display: inline-flex;
        white-space: nowrap;
        will-change: transform;
        animation: hadis-kaydir 44s linear infinite;
    }
    .hadis-marquee-wrap:hover .hadis-marquee-track {
        animation-play-state: paused;
    }
    .hadis-marquee-item {
        font-size: 14px;
        font-weight: 800;
        letter-spacing: 0.5px;
        padding: 0 38px;
        color: #163252;
        text-transform: uppercase;
    }
    @keyframes hadis-kaydir {
        0%   { transform: translateX(0%); }
        100% { transform: translateX(-50%); }
    }

    /* Üstteki 6 modül butonunun her birine ayrı renk */
    [class*="st-key-yilbasi_modul_secim_btn_0"] button {
        background-color: #fef3c7 !important;
        color: #78350f !important;
        border: 2px solid #d97706 !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
    }
    [class*="st-key-yilbasi_modul_secim_btn_1"] button {
        background-color: #dcfce7 !important;
        color: #14532d !important;
        border: 2px solid #16a34a !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
    }
    [class*="st-key-yilbasi_modul_secim_btn_2"] button {
        background-color: #dbeafe !important;
        color: #1e3a8a !important;
        border: 2px solid #2563eb !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
    }
    [class*="st-key-yilbasi_modul_secim_btn_3"] button {
        background-color: #f3e8ff !important;
        color: #581c87 !important;
        border: 2px solid #9333ea !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
    }
    [class*="st-key-yilbasi_modul_secim_btn_4"] button {
        background-color: #ffe4e6 !important;
        color: #881337 !important;
        border: 2px solid #e11d48 !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
    }
    [class*="st-key-yilbasi_modul_secim_btn_5"] button {
        background-color: #ccfbf1 !important;
        color: #134e4a !important;
        border: 2px solid #0d9488 !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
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
        font-size: 24px;
        font-weight: 800;
        color: #0f172a;
        margin: 0 0 8px 0;
        line-height: 1.3;
        text-transform: uppercase;
    }
    .panel-caption {
        font-size: 13.5px;
        color: #334155;
        margin: 0 0 16px 0;
        text-transform: uppercase;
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
        text-transform: uppercase;
    }
    .legal-title {
        color: #7c5228;
        font-weight: 800;
        font-size: 15px;
        letter-spacing: 0.3px;
        margin-bottom: 10px;
        text-transform: uppercase;
    }
    .legal-box p { margin: 0 0 10px 0; }
    .legal-box p:last-child { margin-bottom: 0; }

    .neden-box, .ayet-box, .hadis-box, .bediuzzaman-box, .akif-box {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 6px;
        margin-bottom: 14px;
        line-height: 1.6;
        box-shadow: 0 1px 3px rgba(0,0,0,0.06);
        text-transform: uppercase;
    }
    .neden-box { border-left: 5px solid #d97706; }
    .ayet-box { border-left: 5px solid #16a34a; }
    .hadis-box { border-left: 5px solid #2563eb; }
    .bediuzzaman-box { border-left: 5px solid #9333ea; }
    .akif-box { border-left: 5px solid #e11d48; }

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
        text-transform: uppercase;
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


LEGAL_WARNING = """
<div class="legal-title">⚖️ KAYNAKÇA, YAPAY ZEKÂ VE YASAL BİLGİLENDİRME</div>
<p>BU PLATFORMDA SUNULAN KUR'AN-I KERİM MEALLERİ, AÇIKLAMALAR VE HADİS-İ ŞERİF RİVAYETLERİ KONUYLA İLİŞKİLİ OLARAK YAPAY ZEKÂ DESTEKLİ SİSTEMLER TARAFINDAN DERLENMİŞ, SEÇİLMİŞ VEYA EŞLEŞTİRİLMİŞTİR. AYET MEALLERİNDE BAŞTA DİYANET İŞLERİ BAŞKANLIĞI YAYINLARI OLMAK ÜZERE İLGİLİ İÇERİKLERİN HEMEN ALTINDA BELİRTİLEN KAYNAKLARDAN ALINTI YAPILMAKTA VE YARARLANILMAKTADIR. HADİS-İ ŞERİFLER VE DİĞER RİVAYETLERDE İSE HER BİR METNİN ALTINDA YER ALAN KAYNAK BİLGİSİ ESAS ALINMAKTADIR. YAPAY ZEKÂ TARAFINDAN YAPILAN EŞLEŞTİRME, ÖZETLEME VEYA KAYNAK YÖNLENDİRMELERİNDE BAĞLAM, TERCÜME, HADİS NUMARASI, SIHHAT DERECESİ YA DA ATIF HATALARI OLUŞABİLİR. METİNLERİN ORİJİNAL BAĞLAMI, TEFSİR/ŞERH AÇIKLAMALARI VE İLMÎ DOĞRULUĞU İÇİN HER ZAMAN İLGİLİ TEMEL ESERLERE VE YETKİLİ DİNÎ/RESMÎ KAYNAKLARA BAŞVURULMASI TAVSİYE EDİLİR.</p>
<p>BU SİTE YALNIZCA BİLGİLENDİRME, ARAŞTIRMA VE ÖN İNCELEME AMAÇLI BİR DERLEME ARACIDIR; RESMÎ FETVA, İLMÎ HÜKÜM VEYA BAĞLAYICI DİNÎ TAVSİYE NİTELİĞİ TAŞIMAZ. BİLGİ PAYLAŞIMI AMAÇLIDIR; TİCARETİ YAPILMAZ. İZİNSİZ KOPYALANAMAZ VE FARKLI BİR AMAÇLA KULLANILAMAZ. İÇERİKLERİN KULLANIMINDAN VEYA OLASI YORUM/EKSİKLİKLERDEN DOĞABİLECEK DOĞRUDAN YA DA DOLAYLI HİÇBİR ZARARDAN YAZILIM GELİŞTİRİCİ SORUMLU TUTULAMAZ.</p>
"""

INFO_NOTE = tr_upper(
    "💡 Bilgi Notu: Uygulama bulut sunucularda barındırıldığında uyku moduna geçebilir. "
    "'Yes, get this app back up!' butonuna tıklayarak tekrar aktifleştirebilirsiniz."
)

HADISLER_LISTESI = [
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
]


def buyuk_kum_saati_bandi() -> None:
    """Açık zeminde zamanın geçtiğini gösteren büyük ve hareketli kum saati."""
    st.markdown(
        """
        <div class="kum-saati-banner">
            <div class="kum-saati-metin">
                <h2>⏳ ÖMÜR SERMAYESİ VE GEÇEN ZAMAN</h2>
                <p>
                    ZAMAN DURMAKSIZIN AKMAKTADIR; HER GEÇEN AN GERİ DÖNMEZ. İSLAMÎ MUHASEBE VE KÜLTÜREL ŞUUR,
                    ÖMRÜ GAFLET VE TAKLİTÇİLİKLE DEĞİL, HAKİKAT VE SORUMLULUK BİLİNCİYLE DEĞERLENDİRMEYİ ÖĞÜTLER.
                </p>
            </div>
            <div class="kum-saati-sahne" aria-label="HAREKETLİ KUM SAATİ">
                <svg class="kum-saati-svg" viewBox="0 0 128 176" role="img">
                    <defs>
                        <linearGradient id="camParlaklik" x1="0%" y1="0%" x2="100%" y2="0%">
                            <stop offset="0%" stop-color="#ffffff" stop-opacity="0.75" />
                            <stop offset="50%" stop-color="#fefcf7" stop-opacity="0.35" />
                            <stop offset="100%" stop-color="#d6c7ae" stop-opacity="0.65" />
                        </linearGradient>
                        <linearGradient id="kumRengi" x1="0%" y1="0%" x2="0%" y2="100%">
                            <stop offset="0%" stop-color="#e5b869" />
                            <stop offset="100%" stop-color="#9a6b38" />
                        </linearGradient>
                    </defs>
                    <rect x="14" y="8" width="100" height="14" rx="5" fill="#8c5e2b" stroke="#c9a66b" stroke-width="2" />
                    <rect x="14" y="154" width="100" height="14" rx="5" fill="#8c5e2b" stroke="#c9a66b" stroke-width="2" />
                    <path d="M26 22 H102 C102 62, 74 78, 64 88 C74 98, 102 114, 102 154 H26 C26 114, 54 98, 64 88 C54 78, 26 62, 26 22 Z"
                          fill="url(#camParlaklik)" stroke="#7c5228" stroke-width="3" />
                    <polygon class="ust-kum-poligon" points="34,32 94,32 64,84" fill="url(#kumRengi)" />
                    <line class="kum-akisi" x1="64" y1="84" x2="64" y2="148" stroke="#b47b38" stroke-width="4" stroke-linecap="round" />
                    <polygon class="alt-kum-poligon" points="32,148 96,148 64,114" fill="url(#kumRengi)" />
                </svg>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def hadis_kayan_yazi_bandi() -> None:
    """HADISLER_LISTESI içindeki hadis-i şerifleri büyük harf kayan yazı olarak gösterir."""
    parcalar = "".join(
        f'<span class="hadis-marquee-item">⚡ {html.escape(tr_upper(baslik))}: '
        f'{html.escape(tr_upper(metin))} '
        f'({html.escape(tr_upper(kaynak))})</span>'
        for baslik, metin, kaynak in HADISLER_LISTESI
    )
    st.markdown(
        f"""
        <div class="hadis-marquee-wrap" aria-label="HADİS-İ ŞERİF KAYAN YAZI">
            <div class="hadis-marquee-track">
                {parcalar}
                {parcalar}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def modul_secim_cubugu(
    bolumler: Sequence[Dict[str, str]],
    baslik: str = "MODÜLLER",
    anahtar: str = "yilbasi_modul_secim",
) -> int:
    if not bolumler:
        return 0

    k_aktif = f"{anahtar}_aktif_idx"
    if k_aktif not in st.session_state:
        st.session_state[k_aktif] = 0

    with st.container(border=True):
        st.markdown(f"**{tr_upper(baslik)}**")
        cols = st.columns(3)
        for idx, b in enumerate(bolumler):
            col = cols[idx % 3]
            secili = st.session_state[k_aktif] == idx
            with col:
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


MENU_OPTIONS: List[str] = [
    "🛑 NEDEN KUTLANMAMALI? (GEREKÇELER)",
    "📖 AYETLER VE DİB MEALİ",
    "⚡ HADİS-İ ŞERİFLER VE BENZEŞMEME",
    "📚 BEDİÜZZAMAN HAZRETLERİ",
    "🖋️ MEHMET AKİF ERSOY",
    "🌟 İSLAM ÂLİMLERİNİN GÖRÜŞLERİ",
]

BOLUM_META: List[Dict[str, str]] = [
    {"id": "bolum-1", "ad": MENU_OPTIONS[0]},
    {"id": "bolum-2", "ad": MENU_OPTIONS[1]},
    {"id": "bolum-3", "ad": MENU_OPTIONS[2]},
    {"id": "bolum-4", "ad": MENU_OPTIONS[3]},
    {"id": "bolum-5", "ad": MENU_OPTIONS[4]},
    {"id": "bolum-6", "ad": MENU_OPTIONS[5]},
]


def mod_neden_kutlanmamali() -> None:
    html_icerik = """
    <div class="mod-panel-0">
        <div class="panel-heading">🛑 MİLADİ YILBAŞI VE NOEL KUTLAMALARI NEDEN YAPILMAMALIDIR?</div>
        <div class="neden-box">
            <b>1. AKİDEVİ ESASLAR VE KÜLTÜREL KÖKENLER:</b><br>
            MİLADİ YILBAŞI KUTLAMALARI; NOEL KÜLTÜRÜ, ÇAM SÜSLEME, NOEL BABA FİGÜRÜ GİBİ HRİSTİYANLIK VE ESKİ GELENEKLERLE İLİŞKİLENDİRİLEN UNSURLARI BARINDIRIR. BU KUTLAMALARIN YAPILMAMASI, MÜSLÜMANLARIN KENDİ İNANÇ VE İBADET/BAYRAM ESASLARINI KORUMASI İLE İLGİLİDİR.
        </div>
        <div class="neden-box">
            <b>2. KÜLTÜREL KİMLİK VE BENZEŞMEME İLKESİ:</b><br>
            İSLAM, MÜSLÜMANLARIN KENDİNE HAS BİR ŞAHSİYET SAHİBİ OLMASINI ÖĞÜTLER. "KİM BİR KAVME BENZEŞİRSE O ONDANDIR" İLKESİ GEREĞİ MÜSLÜMANLARIN KENDİ DİNÎ VE KÜLTÜREL ÇİZGİLERİNİ KORUMALARI ESASDIR.
        </div>
        <div class="neden-box">
            <b>3. İSRAF, KUMAR (PİYANGO) VE ALKOL:</b><br>
            YILBAŞI GECELERİ PİYANGO (KUMAR), ALKOL, İSRAF VE ÖLÇÜSÜZ EĞLENCELERİN YAYGINLAŞABİLDİĞİ ORTAMLARA ZEMİN HAZIRLAR; MÜSLÜMANLARIN BU TÜR AŞIRILIKLARDAN UZAK DURMASI GEREKİR.
        </div>
    </div>
    """
    st.markdown(html_icerik, unsafe_allow_html=True)


def mod_ayetler() -> None:
    ayetler_listesi = [
        (
            "FURKÂN SURESİ, 72. AYET",
            "“ONLAR YALAN YERE ŞAHİTLİK ETMEZLER; BOŞ VE ANLAMSIZ ŞEYLERLE KARŞILAŞTIKLARINDA İSE VAKARLA (ORADAN) GEÇİP GİDERLER.”",
            "DİYANET İŞLERİ BAŞKANLIĞI KUR'AN YOLU MEALİ",
        ),
        (
            "CÂSİYE SURESİ, 18. AYET",
            "“SONRA DA SENİ DİN HUSUSUNDA AÇIK BİR ŞERİAT (YOL) ÜZERE KILDIK; ARTIK SEN ONA UY, BİLMEYENLERİN HEVESLERİNE UYMA.”",
            "DİYANET İŞLERİ BAŞKANLIĞI KUR'AN YOLU MEALİ",
        ),
        (
            "ÂL-İ İMRÂN SURESİ, 19. AYET",
            "“ŞÜPHESİZ ALLAH KATINDA DİN İSLÂM'DIR...”",
            "DİYANET İŞLERİ BAŞKANLIĞI KUR'AN YOLU MEALİ",
        ),
        (
            "BAKARA SURESİ, 120. AYET",
            "“SEN ONLARIN DİNLERİNE UYMADIKÇA NE YAHUDİLER NE DE HRİSTİYANLAR ASLA SENDEN RAZI OLMAZLAR...”",
            "DİYANET İŞLERİ BAŞKANLIĞI KUR'AN YOLU MEALİ",
        ),
        (
            "MÂİDE SURESİ, 51. AYET",
            "“EY İMAN EDENLER! YAHUDİLERİ VE HRİSTİYANLARI DOST (VE VELİ) EDİNMEYİN. ONLAR BİRBİRLERİNİN DOSTUDURLAR. SİZDEN KİM ONLARI DOST EDİNİRSE ŞÜPHESİZ O DA ONLARDANDIR...”",
            "DİYANET İŞLERİ BAŞKANLIĞI KUR'AN YOLU MEALİ",
        ),
    ]
    kartlar = "".join(
        f"""
        <div class="ayet-box">
            <b>📖 {baslik}:</b><br>
            {metin}<br>
            <small style="color: #047857;"><i>KAYNAK: {kaynak}</i></small>
        </div>
        """
        for baslik, metin, kaynak in ayetler_listesi
    )
    st.markdown(
        f"""
        <div class="mod-panel-1">
            <div class="panel-heading">📖 KUR'AN-I KERİM'DE KÜLTÜREL BENZEŞMEME VE HAKİKAT ÖLÇÜSÜ (DİB MEALİ)</div>
            {kartlar}
        </div>
        """,
        unsafe_allow_html=True,
    )


def mod_hadisler() -> None:
    kartlar = "".join(
        f"""
        <div class="hadis-box">
            <b>⚡ {tr_upper(baslik)}:</b><br>
            <i>{tr_upper(metin)}</i><br>
            <b>KAYNAK:</b> {tr_upper(kaynak)}
        </div>
        """
        for baslik, metin, kaynak in HADISLER_LISTESI
    )
    st.markdown(
        f"""
        <div class="mod-panel-2">
            <div class="panel-heading">⚡ HADİS-İ ŞERİFLERDE BAŞKALARINA BENZEŞMEME İLKESİ</div>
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
            <b>{tr_upper(baslik)}:</b><br>
            {tr_upper(aciklama)}<br>
            <small style="color: #6b21a8;">📖 KAYNAK: <b>{tr_upper(kaynak)}</b></small>
        </div>
        """
        for baslik, aciklama, kaynak in bediuzzaman_20_ornek
    )
    st.markdown(
        f"""
        <div class="mod-panel-3">
            <div class="panel-heading">📚 BEDİÜZZAMAN SAİD NURSÎ HAZRETLERİ'NİN GÖZÜYLE TAKLİTÇİLİK VE KÜLTÜREL YOZLAŞMA</div>
            <div class="panel-caption">RİSALE-İ NUR KÜLLİYATI EKSENİNDE TAKLİTÇİLİK VE KÜLTÜREL YOZLAŞMAYA DAİR 20 BAŞLIK (TEMATİK ÖZET).</div>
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
            <b>{tr_upper(baslik)}:</b><br>
            {tr_upper(icerik)}<br><br>
            <small style="color: #9f1239;">📖 <b>KAYNAK / ESER:</b> {tr_upper(kaynak)}</small>
        </div>
        """
        for baslik, icerik, kaynak in akif_siir_ve_gorusleri
    )
    st.markdown(
        f"""
        <div class="mod-panel-4">
            <div class="panel-heading">🖋️ MEHMET AKİF ERSOY'UN BATI TAKLİTÇİLİĞİ VE YILBAŞI ÜZERİNE GÖRÜŞLERİ</div>
            <div class="akif-box">
                <b>MİLLÎ ŞAİRİMİZ MEHMET AKİF ERSOY'UN SAFAHAT'TAKİ TAHLİLLERİ:</b><br>
                MEHMET AKİF ERSOY, OSMANLI'NIN SON DÖNEMİNDEN CUMHURİYET'İN İLK YILLARINA KADAR TOPLUMUN İÇİNE DÜŞTÜĞÜ
                KÖRÜ KÖRÜNE TAKLİTÇİLİĞİ, YÜZEYSEL ÖZENTİYİ VE MİLLÎ/AHLAKİ KÖKLERDEN KOPUŞU SERT BİR DİLLE ELEŞTİREN
                MÜTEFEKKİRLERDENDİR. AKİF'İN YAKLAŞIMINDA ASIL MESELE İLİM VE TEKNİĞİN ALINMASI DEĞİL; AHLAKİ ÖLÇÜLER
                UNUTULARAK SEFAHAT VE DIŞ GÖRÜNÜŞ TAKLİTÇİLİĞİNE SAVRULMAKTIR.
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
            <b>{tr_upper(baslik)}:</b> {tr_upper(icerik)}<br>
            <small style="color: #0f766e;">📖 <b>KAYNAK / ESER:</b> {tr_upper(kaynak)}</small>
        </div>
        """
        for baslik, icerik, kaynak in alim_gorusleri_20
    )
    st.markdown(
        f"""
        <div class="mod-panel-5">
            <div class="panel-heading">🌟 İSLAM ÂLİMLERİNİN YILBAŞI VE NOEL KUTLAMALARI HAKKINDAKİ GÖRÜŞLERİ (20 ÖRNEK)</div>
            <div class="alim-grid">{kartlar}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


st.title("🧭 YILBAŞI VE KÜLTÜREL HASSASİYETLER")
buyuk_kum_saati_bandi()
hadis_kayan_yazi_bandi()

secili_idx = modul_secim_cubugu(
    BOLUM_META,
    baslik="MODÜLLER (GÖRÜNTÜLEMEK İSTEDİĞİNİZ BAŞLIĞI SEÇİN)",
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