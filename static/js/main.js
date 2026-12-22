const SEPET_KEY = "ates_coffee_sepet";

const sepetAcBtn = document.getElementById("sepetAc");
const sepetKapatBtn = document.getElementById("sepetKapat");
const sepetPanel = document.getElementById("sepetPanel");
const sepetArka = document.getElementById("sepetArka");
const sepetListe = document.getElementById("sepetListe");
const sepetSayi = document.getElementById("sepetSayi");
const sepetToplam = document.getElementById("sepetToplam");
const sepetTemizleBtn = document.getElementById("sepetTemizle");
const siparisOnaylaBtn = document.getElementById("siparisOnayla");
const bildirimEl = document.getElementById("bildirim");
const menuToggle = document.getElementById("menuToggle");
const anaMenu = document.getElementById("anaMenu");

let bildirimZamanlayici = null;

function sepetiOku() {
    try {
        return JSON.parse(localStorage.getItem(SEPET_KEY)) || [];
    } catch {
        return [];
    }
}

function sepetiKaydet(sepet) {
    localStorage.setItem(SEPET_KEY, JSON.stringify(sepet));
}

function bildirimGoster(metin) {
    if (!bildirimEl) return;
    bildirimEl.textContent = metin;
    bildirimEl.classList.add("goster");
    clearTimeout(bildirimZamanlayici);
    bildirimZamanlayici = setTimeout(() => {
        bildirimEl.classList.remove("goster");
    }, 2200);
}

function sepetiGuncelle() {
    const sepet = sepetiOku();
    const toplamAdet = sepet.reduce((top, u) => top + u.adet, 0);
    const toplamTutar = sepet.reduce((top, u) => top + u.fiyat * u.adet, 0);

    sepetSayi.textContent = toplamAdet;
    sepetToplam.textContent = `${toplamTutar} TL`;

    if (sepet.length === 0) {
        sepetListe.innerHTML = '<p class="sepet-bos">Sepetiniz şu an boş.</p>';
        siparisOnaylaBtn.disabled = true;
        siparisOnaylaBtn.style.opacity = "0.55";
        return;
    }

    siparisOnaylaBtn.disabled = false;
    siparisOnaylaBtn.style.opacity = "1";

    sepetListe.innerHTML = sepet
        .map(
            (urun) => `
            <div class="sepet-satir">
                <img src="${urun.resim}" alt="${urun.ad}">
                <div>
                    <div class="sepet-urun-ad">${urun.ad}</div>
                    <div class="sepet-urun-fiyat">${urun.fiyat * urun.adet} TL</div>
                </div>
                <div class="adet-kontrol">
                    <button type="button" class="adet-btn" data-islem="azalt" data-id="${urun.id}" aria-label="Azalt">-</button>
                    <span>${urun.adet}</span>
                    <button type="button" class="adet-btn" data-islem="artir" data-id="${urun.id}" aria-label="Artır">+</button>
                </div>
            </div>`
        )
        .join("");
}

function sepetAc() {
    sepetPanel.classList.add("acik");
    sepetArka.classList.add("acik");
}

function sepetKapat() {
    sepetPanel.classList.remove("acik");
    sepetArka.classList.remove("acik");
}

function urunEkle(urun) {
    const sepet = sepetiOku();
    const mevcut = sepet.find((u) => u.id === urun.id);
    if (mevcut) {
        mevcut.adet += 1;
    } else {
        sepet.push({ ...urun, adet: 1 });
    }
    sepetiKaydet(sepet);
    sepetiGuncelle();
    bildirimGoster(`${urun.ad} sepete eklendi`);
}

document.querySelectorAll(".ekle-btn, .ekle-btn-buyuk").forEach((btn) => {
    btn.addEventListener("click", () => {
        urunEkle({
            id: Number(btn.dataset.id),
            ad: btn.dataset.ad,
            fiyat: Number(btn.dataset.fiyat),
            resim: btn.dataset.resim,
        });
    });
});

if (sepetListe) {
    sepetListe.addEventListener("click", (e) => {
        const hedef = e.target.closest(".adet-btn");
        if (!hedef) return;
        const id = Number(hedef.dataset.id);
        const islem = hedef.dataset.islem;
        let sepet = sepetiOku();
        const item = sepet.find((u) => u.id === id);
        if (!item) return;

        if (islem === "artir") {
            item.adet += 1;
        } else {
            item.adet -= 1;
            if (item.adet <= 0) {
                sepet = sepet.filter((u) => u.id !== id);
            }
        }
        sepetiKaydet(sepet);
        sepetiGuncelle();
    });
}

if (sepetAcBtn) sepetAcBtn.addEventListener("click", sepetAc);
if (sepetKapatBtn) sepetKapatBtn.addEventListener("click", sepetKapat);
if (sepetArka) sepetArka.addEventListener("click", sepetKapat);

if (sepetTemizleBtn) {
    sepetTemizleBtn.addEventListener("click", () => {
        sepetiKaydet([]);
        sepetiGuncelle();
    });
}

if (siparisOnaylaBtn) {
    siparisOnaylaBtn.addEventListener("click", () => {
        const sepet = sepetiOku();
        if (sepet.length === 0) return;
        sepetiKaydet([]);
        sepetiGuncelle();
        sepetKapat();
        bildirimGoster("Siparişiniz alındı, hazırlanıyor!");
    });
}

if (menuToggle && anaMenu) {
    menuToggle.addEventListener("click", () => {
        anaMenu.classList.toggle("acik");
    });
}

document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") sepetKapat();
});

sepetiGuncelle();
